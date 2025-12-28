import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from User import User
from Mineur import Mineur
from Wallet import Wallet
from Transaction import Transaction
from Blockchain import Blockchain
from Block import Block
import time


class BlockchainGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🔗 Blockchain Interactive GUI")
        self.root.geometry("1200x800")
        self.root.configure(bg='#1e1e2e')
        
        self.blockchain = Blockchain(difficulty=4)
        self.utilisateurs = {}
        self.mineurs = {}
        self.wallets = {}
        self.mempool_transactions = []
        
        self.setup_style()
        self.create_widgets()
        
    def setup_style(self):
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Title.TLabel', font=('Arial', 16, 'bold'), 
                       background='#1e1e2e', foreground='#cdd6f4')
        style.configure('TButton', font=('Arial', 10), padding=10)
        style.configure('TLabel', background='#1e1e2e', foreground='#cdd6f4')
        style.configure('TEntry', fieldbackground='#313244', foreground='#cdd6f4')
        
    def create_widgets(self):
        main_frame = tk.Frame(self.root, bg='#1e1e2e')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        title_label = ttk.Label(main_frame, text="🔗 BLOCKCHAIN INTERACTIVE 🔗", 
                               style='Title.TLabel')
        title_label.pack(pady=10)
        
        left_frame = tk.Frame(main_frame, bg='#1e1e2e')
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, padx=10)
        
        btn_frame = tk.LabelFrame(left_frame, text="Actions", bg='#313244', 
                                 fg='#cdd6f4', font=('Arial', 12, 'bold'))
        btn_frame.pack(fill=tk.X, pady=5)
        
        buttons = [
            ("👤 Créer Utilisateur", self.creer_utilisateur),
            ("⛏️ Créer Mineur", self.creer_mineur),
            ("💸 Créer Transaction", self.creer_transaction),
            ("✅ Valider Transaction", self.valider_transaction),
            ("⛏️ Miner Bloc (3 tx)", self.miner_bloc),
            ("📦 Afficher Mempool", self.afficher_mempool),
            ("📊 Afficher Blockchain", self.afficher_blockchain),
            ("🔍 Vérifier Blockchain", self.verifier_blockchain),
            ("💰 Afficher Soldes", self.afficher_soldes),
            ("📈 Stats Mineurs", self.stats_mineurs)
        ]
        
        for text, command in buttons:
            btn = tk.Button(btn_frame, text=text, command=command, 
                          bg='#89b4fa', fg='#1e1e2e', font=('Arial', 10, 'bold'),
                          relief=tk.RAISED, bd=3, cursor='hand2')
            btn.pack(fill=tk.X, padx=5, pady=3)
        
        lists_frame = tk.LabelFrame(left_frame, text="Participants", 
                                   bg='#313244', fg='#cdd6f4', 
                                   font=('Arial', 12, 'bold'))
        lists_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
        tk.Label(lists_frame, text="👥 Utilisateurs:", bg='#313244', 
                fg='#a6e3a1', font=('Arial', 10, 'bold')).pack(anchor=tk.W, padx=5)
        self.users_listbox = tk.Listbox(lists_frame, bg='#45475a', fg='#cdd6f4',
                                        font=('Arial', 9), height=6)
        self.users_listbox.pack(fill=tk.X, padx=5, pady=2)
        
        tk.Label(lists_frame, text="⛏️ Mineurs:", bg='#313244', 
                fg='#f9e2af', font=('Arial', 10, 'bold')).pack(anchor=tk.W, padx=5)
        self.miners_listbox = tk.Listbox(lists_frame, bg='#45475a', fg='#cdd6f4',
                                         font=('Arial', 9), height=6)
        self.miners_listbox.pack(fill=tk.X, padx=5, pady=2)
        
        right_frame = tk.Frame(main_frame, bg='#1e1e2e')
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10)
        
        console_label = ttk.Label(right_frame, text="📋 Console de sortie", 
                                 style='Title.TLabel')
        console_label.pack()
        
        self.console = scrolledtext.ScrolledText(right_frame, bg='#181825', 
                                                fg='#cdd6f4', font=('Consolas', 9),
                                                wrap=tk.WORD, height=40)
        self.console.pack(fill=tk.BOTH, expand=True, pady=5)
        
        clear_btn = tk.Button(right_frame, text="🗑️ Effacer Console", 
                            command=self.clear_console, bg='#f38ba8', 
                            fg='#1e1e2e', font=('Arial', 9, 'bold'))
        clear_btn.pack(pady=5)
        
    def log(self, message):
        self.console.insert(tk.END, message + "\n")
        self.console.see(tk.END)
        self.root.update()
        
    def clear_console(self):
        self.console.delete(1.0, tk.END)
        
    def update_lists(self):
        self.users_listbox.delete(0, tk.END)
        for nom in self.utilisateurs:
            self.users_listbox.insert(tk.END, f"👤 {nom}")
            
        self.miners_listbox.delete(0, tk.END)
        for nom in self.mineurs:
            self.miners_listbox.insert(tk.END, f"⛏️ {nom}")
    
    def creer_utilisateur(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("Créer un utilisateur")
        dialog.geometry("400x150")
        dialog.configure(bg='#1e1e2e')
        
        tk.Label(dialog, text="Nom de l'utilisateur:", bg='#1e1e2e', 
                fg='#cdd6f4', font=('Arial', 10)).pack(pady=10)
        nom_entry = tk.Entry(dialog, font=('Arial', 10), bg='#313244', 
                           fg='#cdd6f4', width=30)
        nom_entry.pack(pady=5)
        
        def valider():
            nom = nom_entry.get()
            if nom and nom not in self.utilisateurs and nom not in self.mineurs:
                user = User(nom)
                wallet = Wallet(user)
                self.utilisateurs[nom] = user
                self.wallets[nom] = wallet
                
                initial_tx = Transaction(
                    adresse_emetteur="RESEAU",
                    adresse_destinataire=user.get_address(),
                    montant=50.0,
                    frais=0.0,
                    nom_emetteur="Réseau Initial",
                    nom_destinataire=nom
                )
                initial_tx.signature = "INITIAL"
                initial_tx.validee = True
                self.blockchain.pending_transactions.append(initial_tx)
                
                self.log(f"✅ Utilisateur {nom} créé!")
                self.log(f"   Adresse: {user.get_address()[:20]}...")
                self.log(f"   💰 Solde initial: 50.0 BTC\n")
                self.update_lists()
                dialog.destroy()
            else:
                messagebox.showerror("Erreur", "Nom invalide ou déjà existant!")
        
        tk.Button(dialog, text="✅ Créer", command=valider, bg='#a6e3a1', 
                 fg='#1e1e2e', font=('Arial', 10, 'bold')).pack(pady=10)
    
    def creer_mineur(self):
        if not self.utilisateurs:
            messagebox.showwarning("Attention", "Créez d'abord des utilisateurs!")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Créer un mineur")
        dialog.geometry("400x150")
        dialog.configure(bg='#1e1e2e')
        
        tk.Label(dialog, text="Sélectionner l'utilisateur:", bg='#1e1e2e', 
                fg='#cdd6f4', font=('Arial', 10)).pack(pady=10)
        
        utilisateurs_disponibles = [nom for nom in self.utilisateurs.keys() 
                                   if nom not in self.mineurs]
        
        if not utilisateurs_disponibles:
            messagebox.showinfo("Info", "Tous les utilisateurs sont déjà mineurs!")
            dialog.destroy()
            return
        
        user_combo = ttk.Combobox(dialog, values=utilisateurs_disponibles, 
                                 state='readonly', width=30)
        user_combo.pack(pady=10)
        
        def valider():
            nom = user_combo.get()
            if nom:
                user_existant = self.utilisateurs[nom]
                
                mineur = Mineur(nom)
                mineur.private_key = user_existant.private_key
                mineur.public_key = user_existant.public_key
                mineur.public_key_pem = user_existant.public_key_pem
                mineur.private_key_pem = user_existant.private_key_pem
                
                self.mineurs[nom] = mineur
                self.wallets[nom] = Wallet(mineur)
                
                del self.utilisateurs[nom]
                
                self.log(f"✅ {nom} est maintenant un mineur!\n")
                self.update_lists()
                dialog.destroy()
            else:
                messagebox.showerror("Erreur", "Sélectionnez un utilisateur!")
        
        tk.Button(dialog, text="✅ Créer Mineur", command=valider, bg='#f9e2af', 
                 fg='#1e1e2e', font=('Arial', 10, 'bold')).pack(pady=10)
    
    def creer_transaction(self):
        if not self.utilisateurs and not self.mineurs:
            messagebox.showwarning("Attention", "Créez d'abord des utilisateurs!")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Créer une transaction")
        dialog.geometry("450x380")
        dialog.configure(bg='#1e1e2e')
        
        tous_participants = list(self.utilisateurs.keys()) + list(self.mineurs.keys())
        
        tk.Label(dialog, text="Émetteur:", bg='#1e1e2e', fg='#cdd6f4', 
                font=('Arial', 10)).pack(pady=5)
        emetteur_combo = ttk.Combobox(dialog, values=tous_participants, 
                                     state='readonly', width=30)
        emetteur_combo.pack(pady=5)
        
        tk.Label(dialog, text="Destinataire:", bg='#1e1e2e', fg='#cdd6f4', 
                font=('Arial', 10)).pack(pady=5)
        dest_combo = ttk.Combobox(dialog, values=tous_participants, 
                                 state='readonly', width=30)
        dest_combo.pack(pady=5)
        
        tk.Label(dialog, text="Montant (BTC):", bg='#1e1e2e', fg='#cdd6f4', 
                font=('Arial', 10)).pack(pady=5)
        montant_entry = tk.Entry(dialog, font=('Arial', 10), bg='#313244', 
                                fg='#cdd6f4', width=30)
        montant_entry.pack(pady=5)
        
        tk.Label(dialog, text="Frais pour le mineur (BTC):", bg='#1e1e2e', 
                fg='#cdd6f4', font=('Arial', 10)).pack(pady=5)
        frais_entry = tk.Entry(dialog, font=('Arial', 10), bg='#313244', 
                              fg='#cdd6f4', width=30)
        frais_entry.insert(0, "0.5")
        frais_entry.pack(pady=5)
        
        def valider():
            emetteur_nom = emetteur_combo.get()
            dest_nom = dest_combo.get()
            
            try:
                montant = float(montant_entry.get())
                frais = float(frais_entry.get())
                
                if emetteur_nom and dest_nom and montant > 0 and frais >= 0:
                    if emetteur_nom in self.mineurs:
                        emetteur = self.mineurs[emetteur_nom]
                    elif emetteur_nom in self.utilisateurs:
                        emetteur = self.utilisateurs[emetteur_nom]
                    else:
                        messagebox.showerror("Erreur", "Émetteur non trouvé!")
                        return
                    
                    if dest_nom in self.mineurs:
                        destinataire = self.mineurs[dest_nom]
                    elif dest_nom in self.utilisateurs:
                        destinataire = self.utilisateurs[dest_nom]
                    else:
                        messagebox.showerror("Erreur", "Destinataire non trouvé!")
                        return
                    
                    solde_emetteur = self.blockchain.calculer_solde(emetteur.get_address())
                    if solde_emetteur < (montant + frais):
                        messagebox.showerror("Erreur", 
                            f"Solde insuffisant! Solde: {solde_emetteur:.2f}, Requis: {montant + frais:.2f}")
                        return
                    
                    tx = Transaction(
                        emetteur.get_address(),
                        destinataire.get_address(),
                        montant, frais, emetteur_nom, dest_nom,
                        self.wallets[emetteur_nom]
                    )
                    tx.validee = False
                    
                    self.blockchain.transactions_non_validees.append(tx)
                    
                    self.log(f"✅ Transaction créée: {emetteur_nom} → {dest_nom}")
                    self.log(f"   Montant: {montant} BTC | Frais: {frais} BTC")
                    self.log(f"⚠️ NON VALIDÉE - En attente validation mineur")
                    self.log(f"📊 Transactions non validées: {len(self.blockchain.transactions_non_validees)}\n")
                    
                    dialog.destroy()
                else:
                    messagebox.showerror("Erreur", "Données incomplètes!")
            except Exception as e:
                messagebox.showerror("Erreur", f"Erreur: {str(e)}")
        
        tk.Button(dialog, text="✅ Créer Transaction", command=valider, 
                 bg='#89b4fa', fg='#1e1e2e', 
                 font=('Arial', 10, 'bold')).pack(pady=10)
    
    def valider_transaction(self):
        if not self.mineurs:
            messagebox.showwarning("Attention", "Créez d'abord un mineur!")
            return
        
        if not self.blockchain.transactions_non_validees:
            messagebox.showwarning("Attention", "Aucune transaction à valider!")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Valider une transaction")
        dialog.geometry("500x400")
        dialog.configure(bg='#1e1e2e')
        
        tk.Label(dialog, text="Choisir le mineur:", bg='#1e1e2e', fg='#cdd6f4', 
                font=('Arial', 10)).pack(pady=5)
        mineur_combo = ttk.Combobox(dialog, values=list(self.mineurs.keys()), 
                                   state='readonly', width=30)
        mineur_combo.pack(pady=5)
        
        tk.Label(dialog, text="Choisir la transaction:", bg='#1e1e2e', fg='#cdd6f4', 
                font=('Arial', 10)).pack(pady=5)
        
        tx_listbox = tk.Listbox(dialog, bg='#45475a', fg='#cdd6f4',
                               font=('Arial', 9), height=10, width=60)
        tx_listbox.pack(pady=5, padx=10)
        
        for i, tx in enumerate(self.blockchain.transactions_non_validees):
            tx_listbox.insert(tk.END, 
                f"[{i}] {tx.nom_emetteur} → {tx.nom_destinataire}: {tx.montant} BTC (frais: {tx.frais})")
        
        def valider():
            mineur_nom = mineur_combo.get()
            selection = tx_listbox.curselection()
            
            if not mineur_nom:
                messagebox.showerror("Erreur", "Sélectionnez un mineur!")
                return
            
            if not selection:
                messagebox.showerror("Erreur", "Sélectionnez une transaction!")
                return
            
            tx_index = selection[0]
            tx = self.blockchain.transactions_non_validees[tx_index]
            
            self.blockchain.transactions_non_validees.pop(tx_index)
            
            tx.validee = True
            tx.mineur_validateur = mineur_nom
            self.mempool_transactions.append(tx)
            
            self.log(f"✅ Transaction VALIDÉE par {mineur_nom}")
            self.log(f"   {tx.nom_emetteur} → {tx.nom_destinataire}: {tx.montant} BTC")
            self.log(f"   Frais: {tx.frais} BTC")
            self.log(f"📬 MEMPOOL ({len(self.mempool_transactions)}/3)")
            self.log(f"⚠️ Argent pas encore transféré!\n")
            
            if len(self.mempool_transactions) >= 3:
                self.log(f"🎉 MEMPOOL COMPLET! Vous pouvez miner!\n")
            
            dialog.destroy()
        
        tk.Button(dialog, text="✅ Valider", command=valider, bg='#a6e3a1', 
                 fg='#1e1e2e', font=('Arial', 10, 'bold')).pack(pady=10)
    
    def miner_bloc(self):
        if len(self.mempool_transactions) < 3:
            messagebox.showwarning("Attention", 
                f"Il faut 3 tx validées! ({len(self.mempool_transactions)}/3)")
            return
        
        if not self.mineurs:
            messagebox.showwarning("Attention", "Aucun mineur disponible!")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Miner un bloc")
        dialog.geometry("400x150")
        dialog.configure(bg='#1e1e2e')
        
        tk.Label(dialog, text="Choisir le mineur:", bg='#1e1e2e', fg='#cdd6f4', 
                font=('Arial', 10)).pack(pady=10)
        mineur_combo = ttk.Combobox(dialog, values=list(self.mineurs.keys()), 
                                   state='readonly', width=30)
        mineur_combo.pack(pady=5)
        
        def valider():
            mineur_nom = mineur_combo.get()
            if not mineur_nom:
                messagebox.showerror("Erreur", "Sélectionnez un mineur!")
                return
            
            mineur = self.mineurs[mineur_nom]
            
            # Si c'est le premier bloc (après genesis), finaliser le genesis d'abord
            if len(self.blockchain.chain) == 1 and len(self.blockchain.pending_transactions) > 0:
                self.blockchain.finaliser_genesis()
                self.log(f"✅ Bloc Genesis finalisé avec les soldes initiaux\n")
            
            self.log(f"\n{'='*70}")
            self.log(f"⛏️ MINAGE PAR {mineur_nom}")
            self.log(f"⏳ Proof of Work...")
            self.log(f"{'='*70}")
            self.root.update()
            
            transactions_bloc = self.mempool_transactions[:3]
            self.mempool_transactions = self.mempool_transactions[3:]
            
            frais_total = sum(tx.frais for tx in transactions_bloc)
            
            nouveau_bloc = Block(
                index=len(self.blockchain.chain),
                nonce=0,
                prev_hash=self.blockchain.chain[-1].current_hash,
                transactions=transactions_bloc,
                magic_number=int(time.time()),
                miner_signature=None,
                miner_nom=mineur.nom
            )
            
            nouveau_bloc.proof_of_work(self.blockchain.difficulty)
            
            wallet_mineur = Wallet(mineur)
            nouveau_bloc.signer_bloc(wallet_mineur)
            
            self.blockchain.chain.append(nouveau_bloc)
            mineur.incrementer_blocs_mines()
            
            recompense_minage = 3.125
            recompense_totale = frais_total + recompense_minage
            
            reward_tx = Transaction(
                adresse_emetteur="RESEAU",
                adresse_destinataire=mineur.get_address(),
                montant=recompense_totale,
                frais=0.0,
                nom_emetteur="Réseau",
                nom_destinataire=mineur.nom
            )
            reward_tx.signature = "REWARD"
            reward_tx.validee = True
            
            self.blockchain.pending_transactions = [reward_tx]
            
            mineur.ajouter_recompense(recompense_minage)
            mineur.frais_collectes += frais_total
            
            self.log(f"✅ BLOC #{len(self.blockchain.chain)-1} MINÉ!")
            self.log(f"📦 Hash: {nouveau_bloc.current_hash[:40]}...")
            self.log(f"🎲 Nonce: {nouveau_bloc.nonce}")
            self.log(f"💰 Frais: {frais_total:.6f} BTC")
            self.log(f"💰 Récompense: {recompense_minage} BTC")
            self.log(f"💵 TOTAL: {recompense_totale:.6f} BTC")
            self.log(f"✅ Soldes mis à jour!\n")
            
            dialog.destroy()
        
        tk.Button(dialog, text="⛏️ Miner", command=valider, bg='#f9e2af', 
                 fg='#1e1e2e', font=('Arial', 10, 'bold')).pack(pady=10)
    
    def afficher_mempool(self):
        self.log(f"\n{'='*70}")
        self.log(f"📬 MEMPOOL")
        self.log(f"{'='*70}")
        self.log(f"Validées: {len(self.mempool_transactions)}/3")
        
        if self.mempool_transactions:
            self.log("\n✅ Transactions validées:")
            for i, tx in enumerate(self.mempool_transactions, 1):
                self.log(f"  [{i}] {tx.nom_emetteur} → {tx.nom_destinataire}")
                self.log(f"      {tx.montant} BTC | Frais: {tx.frais} BTC")
                self.log(f"      Par: {tx.mineur_validateur}")
        else:
            self.log("Mempool vide")
        
        self.log(f"\n⚠️ Non validées: {len(self.blockchain.transactions_non_validees)}")
        if self.blockchain.transactions_non_validees:
            for i, tx in enumerate(self.blockchain.transactions_non_validees, 1):
                self.log(f"  [{i}] {tx.nom_emetteur} → {tx.nom_destinataire}: {tx.montant} BTC")
        
        self.log(f"{'='*70}\n")
    
    def afficher_blockchain(self):
        self.log(f"\n{'='*80}")
        self.log(f"{' '*25}🔗 BLOCKCHAIN")
        self.log(f"{'='*80}\n")
        
        for i, bloc in enumerate(self.blockchain.chain):
            self.log(f"📦 BLOC #{i} - {bloc.miner_nom}")
            
            # Afficher le hash du bloc précédent (sauf pour le genesis)
            if i > 0:
                self.log(f"🔗 Hash Précédent: {bloc.prev_hash[:60]}")
            else:
                self.log(f"🔗 Hash Précédent:000000000000000000000000000000000000000000000000000000000000")
            
            self.log(f"🔐 Hash Actuel: {bloc.current_hash[:60]}")
            self.log(f"🎲 Nonce: {bloc.nonce}")
            self.log(f"📊 Transactions: {len(bloc.transactions)}")
            
            if bloc.transactions:
                for j, tx in enumerate(bloc.transactions, 1):
                    self.log(f"  [{j}] {tx.nom_emetteur} → {tx.nom_destinataire}: {tx.montant} BTC")
            
            self.log("")
        
        self.log(f"{'='*80}\n")
    
    def verifier_blockchain(self):
        self.log(f"\n🔍 VÉRIFICATION\n")
        valide = self.blockchain.verifier_chaine()
        if valide:
            messagebox.showinfo("Vérification", "✅ Blockchain valide!")
    
    def afficher_soldes(self):
        self.log(f"\n{'='*70}")
        self.log("💰 SOLDES")
        self.log(f"{'='*70}")
        
        for nom in self.utilisateurs:
            solde = self.blockchain.calculer_solde(
                self.utilisateurs[nom].get_address()
            )
            self.log(f"👤 {nom}: {solde:.6f} BTC")
        
        for nom in self.mineurs:
            solde = self.blockchain.calculer_solde(
                self.mineurs[nom].get_address()
            )
            self.log(f"⛏️ {nom}: {solde:.6f} BTC")
        
        self.log(f"{'='*70}\n")
    
    def stats_mineurs(self):
        if not self.mineurs:
            messagebox.showinfo("Info", "Aucun mineur.")
            return
        
        self.log(f"\n{'='*70}")
        self.log("📈 STATS MINEURS")
        self.log(f"{'='*70}\n")
        
        for nom, mineur in self.mineurs.items():
            self.log(f"⛏️ {mineur.nom}")
            self.log(f"   Blocs: {mineur.blocs_mines}")
            self.log(f"   Récompenses: {mineur.recompenses_totales:.6f} BTC")
            self.log(f"   Frais: {mineur.frais_collectes:.6f} BTC")
            self.log(f"   TOTAL: {mineur.gains_total():.6f} BTC\n")
        
        self.log(f"{'='*70}\n")


def main():
    root = tk.Tk()
    app = BlockchainGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()