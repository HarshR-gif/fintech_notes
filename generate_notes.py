import os
import json

# Define the file paths
html_path = r"c:\Users\Harsh\Desktop\fintech\index.html"
css_path = r"c:\Users\Harsh\Desktop\fintech\style.css"
js_path = r"c:\Users\Harsh\Desktop\fintech\script.js"

# Create script directory
os.makedirs(r"c:\Users\Harsh\Desktop\fintech", exist_ok=True)

# ----------------- JS DATA DICTIONARY -----------------
# We define the data structures directly in script.js, but let's generate it clean.
# We will write the scripts.

js_content = """// Fintech Lectures Study Hub Data
const lecturesData = [
  {
    id: 1,
    title: "Lecture 1: Introduction to Fintech",
    description: "What is fintech, how it blends money with technology, and how it is shaking up the business world.",
    concepts: [
      {
        name: "Fintech",
        definition: "A combination of the words 'Financial' (money) and 'Technology' (computers/software). It means using smart computer programs, apps, and websites to make borrowing, saving, and spending money super fast, cheap, and easy.",
        jargon: "Financial: Anything related to managing money, bills, or savings.",
        analogy: "Traditional banking is like sending a physical letter through the post office. Fintech is like sending an instant text message on your phone.",
        takeaway: "Fintech makes financial services accessible to everyone with a smartphone, skipping old branch lines."
      },
      {
        name: "Unicorn (Business)",
        definition: "A private startup company that has grown so fast and is so successful that it is valued at over $1 billion.",
        jargon: "Valuation: The calculated total price of a company. Startup: A new company built to grow fast.",
        analogy: "It's called a unicorn because growing a business that big and fast is as rare and magical as finding a real unicorn in the wild!",
        takeaway: "Many fintech startups become unicorns overnight because their digital services scale globally instantly."
      },
      {
        name: "Core Banking System",
        definition: "The central computerized database of a bank. It links all branches together, making your money records accessible from any branch or ATM in the world, not just where you opened your account.",
        jargon: "Database: A organized digital storage system on a computer server.",
        analogy: "Think of your favorite multiplayer online game. Your game character's level and items are stored on the game's cloud server. You can log in and play from a console at home, your phone, or a friend's house, and your progress is always updated. That's how a core banking system keeps your money records updated everywhere.",
        takeaway: "It makes the idea of a local bank branch obsolete since you can access your funds anywhere."
      },
      {
        name: "MICR & OCR",
        definition: "Technologies that help banks read checks automatically. MICR stands for Magnetic Ink Character Recognition, which uses special magnetic ink that machines can read. OCR stands for Optical Character Recognition, which turns images of text into digital text.",
        jargon: "Character Recognition: A computer's ability to read and understand letters/numbers.",
        analogy: "MICR is like the barcode on your snack bag that the grocery store clerk scans instantly. OCR is like taking a picture of a textbook page with your phone and being able to copy and paste the text into a message.",
        takeaway: "By letting machines read checks, banks reduce human error and process thousands of checks a day."
      },
      {
        name: "Fraud Detection",
        definition: "Smart computer programs that monitor your spending habits 24/7. If they notice any strange activity that doesn't fit your normal patterns, they automatically freeze the card to protect you.",
        jargon: "Pattern recognition: Computers analyzing data to see what is normal and what is odd.",
        analogy: "Imagine a security guard who knows you always buy ice cream for $5. If they suddenly see someone in a ski mask trying to buy a $1,000 TV using your wallet, the guard will step in and stop them. That's what fraud detection does for your bank account.",
        takeaway: "If you suddenly make a very large purchase, your bank might call you to verify it because of these programs."
      },
      {
        name: "Algorithmic (Program) Trading",
        definition: "Using computer programs to automatically buy or sell stocks in milliseconds based on pre-set rules.",
        jargon: "Algorithm: A list of step-by-step instructions that a computer follows to solve a problem.",
        analogy: "Imagine setting an alarm that says: 'If the price of my favorite game drops below $10, buy it immediately. If it rises above $20, sell it to someone else.' The computer does this in a fraction of a second, much faster than a human could react.",
        takeaway: "Most of the trading in modern stock markets is done by computers, not humans."
      },
      {
        name: "Payment Rails",
        definition: "The invisible digital pipelines and highways that banks and payment systems use to move money from one account to another.",
        jargon: "Remittance: The transfer of money from one party to another.",
        analogy: "Think of train tracks. If you want to send cargo from one city to another, you need train tracks. Payment rails are the digital tracks that carry your money between banks (like Visa or Ripple).",
        takeaway: "Newer payment rails like Ripple can move money internationally in seconds for tiny fees."
      },
      {
        name: "Cryptography",
        definition: "The mathematical science of locking and hiding digital information so that only the sender and receiver can read it.",
        jargon: "Encryption: Coding information. Decryption: Decoding locked information.",
        analogy: "Writing a secret note to your friend using a secret code that only the two of you know how to crack. Even if another classmate steals the paper, they will just see gibberish.",
        takeaway: "Cryptography is the foundation of security on the internet, protecting passwords and credit cards."
      },
      {
        name: "Blockchain",
        definition: "A shared, unchangeable digital ledger (record book) that is copied across a huge network of computers. Any update is verified by the whole network, making it impossible to hack or alter.",
        jargon: "Distributed Ledger: A database that is spread out and owned by everyone in a network, not a single center.",
        analogy: "Imagine a classroom where every student keeps a notebook listing who has what toys. If one student tries to sneakily write in their notebook that they own everyone's toys, all the other students will check their own notebooks, notice the cheat, and reject the change. That is blockchain.",
        takeaway: "It removes the need for a central trust holder, like a bank, to prove who owns what."
      },
      {
        name: "Smart Contracts",
        definition: "Computer programs stored on a blockchain that automatically execute agreements when certain pre-set conditions are met.",
        jargon: "Self-executing: Running on its own without a human having to push a button.",
        analogy: "A vending machine. You put in the correct coins, press the button, and the machine automatically drops your soda. You don't need a store clerk or a lawyer to write a contract and hand you the drink.",
        takeaway: "Smart contracts automate business deals without needing expensive lawyers or middlemen."
      },
      {
        name: "Disruptive Technology",
        definition: "A new invention that completely changes how we do things, wiping out old businesses that fail to adapt.",
        jargon: "Disruption: Upending the traditional market structure.",
        analogy: "Smartphones completely wiped out payphones and street telephone booths. The payphones were disrupted because the new tech was so much better.",
        takeaway: "Fintech is a disruptive tech because it is making traditional physical bank branches obsolete."
      },
      {
        name: "Intermediaries (Middlemen)",
        definition: "People or companies that stand between the creator of a product and the buyer, taking a cut of the money (fees).",
        jargon: "Brokerage: Fee charged by an intermediary for facilitating a transaction.",
        analogy: "A ticket scalper who buys tickets to a show and sells them to you for double the price. Fintech apps allow you to buy directly, cutting out the scalper.",
        takeaway: "One of the main goals of fintech is to remove middlemen to make transactions direct and cheaper."
      }
    ],
    quiz: {
      question: "Which of the following is a good analogy for a Core Banking System?",
      options: [
        "A lockbox in your bedroom that only you can open.",
        "An online video game where your player data is saved on the cloud and accessible from any device.",
        "A physical diary that you have to write in with a pen.",
        "A mailbox where you drop physical letters."
      ],
      answer: 1,
      explanation: "A Core Banking System stores your account details on a central server, allowing you to access your money from any branch or ATM globally, just like cloud gaming allows you to play from any console."
    }
  },
  {
    id: 2,
    title: "Lecture 2: Digital Payment Systems",
    description: "The mechanics of moving money without paper bills, and the rise of mobile payment networks.",
    concepts: [
      {
        name: "Digital Payment",
        definition: "Moving monetary value using electronic signals (bits and bytes) instead of exchanging physical paper notes or coins.",
        jargon: "Electronic transaction: Data transmission representing value swap.",
        analogy: "Sending your friend a digital heart emoji instead of mailing a paper valentine card.",
        takeaway: "Digital payments keep records automatically and speed up commerce."
      },
      {
        name: "Payer & Payee",
        definition: "The Payer is the person giving the money, and the Payee is the person receiving the money.",
        jargon: "Settlement: The final transfer of funds from payer to payee.",
        analogy: "When you play Monopoly, the player who lands on a property is the Payer (giving rent), and the owner of that property is the Payee (receiving rent).",
        takeaway: "Every transaction requires a payer, a payee, and a channel to connect them."
      },
      {
        name: "Debit vs Credit Card",
        definition: "A Debit Card spends money that you already have in your bank account, pulling it out immediately. A Credit Card lets you borrow money up to a certain limit to buy things, which you pay back later.",
        jargon: "Credit Limit: The maximum amount of borrowed money a card company allows you to spend.",
        analogy: "A debit card is like taking money directly out of your piggy bank. A credit card is like borrowing a toy from a store and promising your parents you'll pay them back for it at the end of the month.",
        takeaway: "Debit cards prevent debt, while credit cards offer convenience and short-term borrowing."
      },
      {
        name: "UPI (Unified Payments Interface)",
        definition: "An instant, real-time payment system developed in India that allows you to link multiple bank accounts to a single mobile app and transfer money directly bank-to-bank for free.",
        jargon: "Real-time settlement: Transferring funds instantly without delays.",
        analogy: "Imagine passing a ball directly to your friend on the playground, instead of throwing it to a teacher, who throws it to a referee, who finally hands it to your friend.",
        takeaway: "UPI cuts out intermediate fees, making payments fast and free for roadside merchants and shoppers alike."
      },
      {
        name: "Prepaid Wallet",
        definition: "A digital wallet where you load cash beforehand and can only spend up to the amount loaded in the wallet (like Paytm or PhonePe).",
        jargon: "Pre-funded: Loaded with capital before transaction.",
        analogy: "A gift card to a video game store. You put $20 on it, and you can only buy items up to $20.",
        takeaway: "Wallets keep your primary bank account safe since you only load small amounts for daily usage."
      }
    ],
    quiz: {
      question: "What is the key difference between a Credit Card and a Debit Card?",
      options: [
        "A debit card lets you borrow money, while credit card uses your savings.",
        "A debit card pulls money from your bank account instantly, while a credit card lets you borrow money to pay back later.",
        "Credit cards are only made of plastic, while debit cards are made of metal.",
        "There is no difference."
      ],
      answer: 1,
      explanation: "Debit pulls from existing bank balance, while Credit is a short-term loan that must be repaid."
    }
  },
  {
    id: 3,
    title: "Lecture 3: Credit Card Transactions",
    description: "Who gets a piece of the pie when you swipe your card? The hidden banks and fees behind a single transaction.",
    concepts: [
      {
        name: "Cardholder & Merchant",
        definition: "The Cardholder is the customer who carries the card to buy things. The Merchant is the seller (like a grocery store or restaurant) who accepts the card.",
        jargon: "Point of Sale (POS): The physical location or machine where the payment occurs.",
        analogy: "In a video game store, you are the Cardholder playing the hero, and the store clerk is the Merchant selling you potions.",
        takeaway: "The merchant must install card readers to participate in this network."
      },
      {
        name: "Card Issuer (Issuer Bank)",
        definition: "The bank that gave the cardholder their card, manages their account, checks their eligibility, and guarantees payment to the merchant.",
        jargon: "Underwriting: Evaluating creditworthiness before lending money.",
        analogy: "Your parents giving you a special card with a weekly allowance limit. They check that you've been doing chores before giving it to you.",
        takeaway: "The issuer takes the risk that the cardholder might not pay back their credit balance."
      },
      {
        name: "Card Acquirer (Acquirer Bank)",
        definition: "The merchant's bank that processes card payments for the merchant, collects the money from the issuer bank, and deposits it into the merchant's account.",
        jargon: "Merchant Account: A special bank account that allows businesses to accept credit/debit cards.",
        analogy: "The cashier's locked cash register where all the shop's earnings are stored safely during the day.",
        takeaway: "The acquirer provides the merchant with POS terminals and processing software."
      },
      {
        name: "Card Scheme / Network",
        definition: "Global organizations (like Visa, Mastercard, or RuPay) that set the rules, build the digital networks, and connect issuer banks with acquirer banks.",
        jargon: "Interoperability: The ability of different systems and banks to work together smoothly.",
        analogy: "The national highway system that allows cars from different cities to drive to any destination safely.",
        takeaway: "Networks don't issue cards or lend money; they just act as the highway traffic controller."
      },
      {
        name: "MDR (Merchant Discount Rate)",
        definition: "A processing fee (usually 1.5% to 3%) that merchants must pay to accept credit cards. This fee is split among the acquirer bank, the issuer bank, and the card network.",
        jargon: "Interchange Fee: The fee paid by the acquirer to the issuer during a transaction.",
        analogy: "Imagine buying a slice of pizza for $10, but the pizza maker only gets $9.80 because they have to give $0.20 to the delivery boy, the cashier, and the oven owner as a service fee.",
        takeaway: "MDR is why some small shopkeepers prefer cash or UPI over credit cards, as cards reduce their profits."
      }
    ],
    quiz: {
      question: "Who is the Card Issuer in a credit card transaction?",
      options: [
        "The shopkeeper selling the goods.",
        "The customer buying the product.",
        "The bank that evaluated the customer and gave them the card.",
        "Visa or Mastercard."
      ],
      answer: 2,
      explanation: "The Card Issuer is the customer's bank (e.g. HDFC, Chase) that gives the customer the card."
    }
  },
  {
    id: 4,
    title: "Lecture 4: Mobile Payment Technologies",
    description: "How your phone talks to the store's register. Exploring QR codes, NFC, and MST.",
    concepts: [
      {
        name: "QR Code (Quick Response)",
        definition: "A black-and-white square grid that acts as a visual barcode. It holds text or payment addresses that your phone camera can scan to identify the payee instantly.",
        jargon: "Two-dimensional barcode: A code that stores data vertically and horizontally.",
        analogy: "A secret picture code. When your phone camera looks at it, it translates the drawing into a message like 'Pay $5 to Bob's Pizza Store.'",
        takeaway: "QR codes are very cheap for merchants because they just need to print a piece of paper."
      },
      {
        name: "NFC (Near Field Communication)",
        definition: "A short-range wireless technology (usually works under 4 centimeters) that lets your phone send payment details to a payment terminal just by tapping it.",
        jargon: "Radio Frequency Identification (RFID): Using radio waves to identify and track tags.",
        analogy: "A secret handshake. You hold your phone close to the reader, they exchange a quick radio-signal high-five, and the payment is approved.",
        takeaway: "NFC is used for tap-and-go cards and phone wallets like Apple Pay and Google Pay."
      },
      {
        name: "MST (Magnetic Secure Transmission)",
        definition: "A technology (pioneered by Samsung Pay) that emits magnetic waves that mimic the magnetic stripe on a physical credit card, allowing phones to work on old swipe-only card readers.",
        jargon: "Magnetic stripe reader: The old reader slot that reads details when a card is slid through.",
        analogy: "A gadget that mimics a physical key by sending a magnetic code to trick a lock into opening, without ever inserting a real key.",
        takeaway: "MST allows mobile payments to work on older payment machines that do not have NFC readers."
      }
    ],
    quiz: {
      question: "Which technology allows you to tap your phone on a payment machine to pay?",
      options: [
        "OCR (Optical Character Recognition)",
        "NFC (Near Field Communication)",
        "MICR (Magnetic Ink Character Recognition)",
        "SMS message"
      ],
      answer: 1,
      explanation: "NFC is the short-range radio wave technology that enables tap-to-pay transactions."
    }
  },
  {
    id: 5,
    title: "Lecture 5: The Nature of Money",
    description: "From seashells and gold to digital coins. How money evolved and why it works.",
    concepts: [
      {
        name: "Barter System",
        definition: "Directly trading goods or services for other goods or services without using any money.",
        jargon: "Coincidence of Wants: A situation where two people have exactly what the other person wants, allowing a trade.",
        analogy: "Trying to trade your yellow pencil for your classmate's blue pen, but they refuse because they only want a red eraser.",
        takeaway: "Barter is difficult because finding a perfect match of wants takes too much time."
      },
      {
        name: "Medium of Exchange",
        definition: "A primary function of money. It is an item that everyone agrees to accept in exchange for goods and services.",
        jargon: "Liquidity: How easily an asset can be converted into spendable cash.",
        analogy: "Using arcade tokens to play games instead of trying to trade your shoes or lunchbox for a turn on the cabinet.",
        takeaway: "Money acts as a universal token that breaks the barter problem."
      },
      {
        name: "Store of Value",
        definition: "A function of money that allows it to be saved and spent in the future without losing its purchasing power or rotting away.",
        jargon: "Purchasing Power: The value of money measured by how many items it can buy.",
        analogy: "Saving digital gold coins in a video game account to buy a cool skin next year, instead of hoarding fresh apples which will rot in a week.",
        takeaway: "Inflation can slowly erode how good money is as a store of value over long periods."
      },
      {
        name: "Unit of Account",
        definition: "A function of money that provides a common scale or yardstick to measure and compare the value of different goods and services.",
        jargon: "Common denominator: A shared metric used to evaluate different values.",
        analogy: "A ruler. A ruler measures height in inches, and a Unit of Account measures price in dollars (e.g., a shirt is $20, and a computer is $800). It helps you compare them easily.",
        takeaway: "It allows us to keep simple accounting books instead of tracking trades like '1 house = 50 cows = 200 bags of wheat.'"
      },
      {
        name: "Fiat Money",
        definition: "Money that has no intrinsic value (like gold or silver) but is valuable because a government declares it is legal tender and people trust that government.",
        jargon: "Legal Tender: Coins or bank notes that must be accepted if offered in payment of a debt.",
        analogy: "Monopoly money, but the whole country agrees it's real and uses it to buy actual groceries.",
        takeaway: "Modern paper currencies (like Rupees, Dollars, and Euros) are all fiat money."
      }
    ],
    quiz: {
      question: "Which of the following is an example of Fiat Money?",
      options: [
        "A physical gold coin.",
        "A 100-Rupee paper note.",
        "A bag of wheat used to buy a chicken.",
        "An arcade game token."
      ],
      answer: 1,
      explanation: "A paper banknote is fiat money because it has no value on its own (it is just paper), but is valuable because the government declares it so."
    }
  },
  {
    id: 6,
    title: "Lecture 6: Commercial Banking & Credit Creation",
    description: "How banks multiply money, and the physical constraints of traditional brick-and-mortar banking.",
    concepts: [
      {
        name: "Central Bank",
        definition: "The government bank that controls the country's money supply, prints currency, and supervises all commercial banks (e.g., RBI in India, Fed in US).",
        jargon: "Monetary Policy: Actions taken by a central bank to manage interest rates and money supply.",
        analogy: "The referee of a sports match who makes the rules, watches the players, and controls how many balls are on the field.",
        takeaway: "Central banks do not serve regular customers; they act as the bank for other banks."
      },
      {
        name: "Fractional Reserve Banking",
        definition: "A system where banks keep only a small percentage (fraction) of customers' deposits in cash and lend the rest out to borrowers to earn interest.",
        jargon: "Reserve Ratio: The percentage of deposits a bank must keep in cash and not lend out.",
        analogy: "A bicycle-sharing app. The company has 100 members but only owns 10 bikes because they assume not everyone will ride at the exact same minute. If all 100 members show up to ride at once, the system breaks. That is a bank run.",
        takeaway: "This system relies on trust. If everyone runs to withdraw their money at once, the bank fails."
      },
      {
        name: "Credit Creation (Money Multiplier)",
        definition: "The process where banks create new 'virtual' money. When a bank lends out your deposit, the borrower deposits it in another bank, which lends it out again, repeating the cycle.",
        jargon: "Liquidity creation: Making more spendable funds available in the economy.",
        analogy: "Lending your favorite comic book to Bob. Bob lends it to Charlie. Now, both Bob and Charlie feel like they have a comic book to read, even though there is only one physical book in existence.",
        takeaway: "Most of the money in the economy exists as digital bank entries, not printed cash."
      },
      {
        name: "Traditional Bank Constraints",
        definition: "The limits and costs of old banks, such as requiring expensive physical buildings, safes, security guards, face-to-face tellers, and slow paperwork.",
        jargon: "Overhead costs: The ongoing expenses of operating a physical business location.",
        analogy: "A physical library. To get a book, you have to travel there, search the shelves, check it out with a librarian, and return it. A fintech app is like downloading an ebook instantly on your phone.",
        takeaway: "Physical overhead makes traditional banking slow and expensive for small transactions."
      }
    ],
    quiz: {
      question: "How does Fractional Reserve Banking work?",
      options: [
        "Banks keep 100% of your deposits in their safes at all times.",
        "Banks lend out all of your money and keep nothing in reserve.",
        "Banks keep a small fraction of deposits in reserve and lend out the rest to earn interest.",
        "Banks print new paper money in their vaults."
      ],
      answer: 2,
      explanation: "Banks keep a small percentage (reserve) for daily withdrawals and lend the rest to make a profit."
    }
  },
  {
    id: 7,
    title: "Lecture 7: Crowdfunding Introduction",
    description: "Bypassing big venture capitalists. How the internet lets ideas get funded directly by the crowd.",
    concepts: [
      {
        name: "Crowdfunding",
        definition: "Raising small amounts of money from a large group of people (the crowd) over the internet to fund a new project, business, or cause.",
        jargon: "Capital: Wealth in the form of money used to start a business.",
        analogy: "Instead of asking one rich uncle for $100 to buy a board game, you ask 100 classmates to give you $1 each.",
        takeaway: "It democratizes funding, letting anyone raise money without needing a bank loan."
      },
      {
        name: "Initiator",
        definition: "The person, startup, or organization that has the idea or project and is seeking money to bring it to life.",
        jargon: "Campaigner: The creator of a crowdfunding drive.",
        analogy: "The game developer who designs a cool new video game and pitches it to the class.",
        takeaway: "The initiator must create a compelling pitch video and explain how they will use the funds."
      },
      {
        name: "Contributor (Funder)",
        definition: "An individual who pitches in money to a crowdfunding campaign to support the project.",
        jargon: "Backer: A contributor who supports a creative project.",
        analogy: "The students who give $1 each because they really want to play the game when it's finished.",
        takeaway: "Contributors are usually regular people, not professional investors."
      },
      {
        name: "Crowdfunding Platform",
        definition: "The website that connects initiators with contributors and handles the payments (like Kickstarter, Indiegogo, or GoFundMe).",
        jargon: "Escrow: A financial arrangement where a third party holds funds until conditions are met.",
        analogy: "The school bulletin board where you pin your game pitch poster and hang a collection bucket.",
        takeaway: "The platform charges a small fee (usually 5%) from the raised money for its service."
      }
    ],
    quiz: {
      question: "Who is the 'Initiator' in a crowdfunding campaign?",
      options: [
        "The website that hosts the project.",
        "The person who has the idea and is raising the money.",
        "The customer who donates money.",
        "The government regulator."
      ],
      answer: 1,
      explanation: "The Initiator is the project creator who launches the campaign to raise money."
    }
  },
  {
    id: 8,
    title: "Lecture 8: Types of Crowdfunding",
    description: "Donations, rewards, equity, and debt. The four ways to fund a project.",
    concepts: [
      {
        name: "Donation Crowdfunding",
        definition: "Contributors give money to support a charitable cause, disaster relief, or community project without expecting any material return.",
        jargon: "Philanthropy: The desire to promote the welfare of others through donations.",
        analogy: "Dropping coins into a charity box to help an animal shelter buy food for puppies.",
        takeaway: "Backers participate simply for the good feeling of helping others."
      },
      {
        name: "Reward Crowdfunding",
        definition: "Contributors give money to help create a new product, and in return, they receive the product early or get a cool perk (like a discount or limited edition).",
        jargon: "Pre-sales: Selling a product to customers before it is manufactured.",
        analogy: "Paying a baker $10 before they bake a cake, on the promise that they will give you a fresh slice as soon as it comes out of the oven.",
        takeaway: "Kickstarter is the most famous example of reward-based crowdfunding."
      },
      {
        name: "Equity Crowdfunding",
        definition: "Contributors invest money in a startup company and receive a small share of ownership (equity) in return. If the company makes a profit, they make money.",
        jargon: "Shares/Equity: Units of ownership interest in a corporation.",
        analogy: "Buying a tiny slice of your friend's lemonade stand. If they sell lots of lemonade, you get a small portion of the cash they make.",
        takeaway: "It allows regular people to invest in early-stage startups, which was previously restricted to rich investors."
      },
      {
        name: "Debt Crowdfunding (P2P Lending)",
        definition: "Lending money to a business or individual with the expectation that they will repay the principal along with interest over time.",
        jargon: "Principal: The original amount of money lent, excluding interest.",
        analogy: "Lending your friend $10 to buy a toy, and they promise to pay you back $11 next week.",
        takeaway: "It acts like a crowd-sourced loan, bypassing standard bank rates."
      },
      {
        name: "Market Validation",
        definition: "Using a crowdfunding campaign to prove that people actually want to buy your product before you spend money building a factory.",
        jargon: "Proof of concept: Demonstration that a product idea is feasible and has market demand.",
        analogy: "Asking your friends who wants a slice of cake before you bake it, so you don't waste ingredients baking a cake nobody wants.",
        takeaway: "If a campaign fails to hit its target, the initiator knows the idea needs tweaking without losing their savings."
      }
    ],
    quiz: {
      question: "Which type of crowdfunding gives back shares of the company to investors?",
      options: [
        "Donation Crowdfunding",
        "Reward Crowdfunding",
        "Equity Crowdfunding",
        "Debt Crowdfunding"
      ],
      answer: 2,
      explanation: "Equity Crowdfunding gives investors shares (equity) representing partial ownership of the company."
    }
  },
  {
    id: 9,
    title: "Lecture 9: Crowdfunding Risks & P2P Lending",
    description: "The dark side of crowdfunding and how peer-to-peer lending matching works.",
    concepts: [
      {
        name: "Default Risk",
        definition: "The danger that the project initiator runs into technical problems or runs out of money and cannot deliver the promised product.",
        jargon: "Insolvency: Being unable to pay debts or fulfill obligations.",
        analogy: "Promising to build a giant treehouse for the neighborhood kids, but running out of wood and money halfway through.",
        takeaway: "Crowdfunding backing is not a guaranteed shop purchase; projects can and do fail."
      },
      {
        name: "Fraud Risk",
        definition: "The risk that the initiator is a scammer who creates a fake pitch, collects the money, and disappears.",
        jargon: "Due Diligence: Investigation of a business or person before signing a contract.",
        analogy: "A classmate collecting money promising to bring a cool game next day, but spending it all on candy and never bringing the game.",
        takeaway: "Platforms verify identities, but backers should still research the initiator's background."
      },
      {
        name: "IP Risk (Intellectual Property)",
        definition: "The danger that showcasing your innovative idea on an open internet platform allows a copycat company to steal it and build it faster than you.",
        jargon: "Patent: Government authority conferring a right to exclude others from making a product.",
        analogy: "Showing your cool drawing to the class, and a big kid copies it, colors it in, and sells it before you can finish yours.",
        takeaway: "Initiators must balance the need for publicity with the risk of being copied."
      },
      {
        name: "P2P Lending (Peer-to-Peer)",
        definition: "Online platforms that match individual lenders directly with borrowers, completely bypassing the traditional bank middleman.",
        jargon: "Disintermediation: Removing intermediaries from a transaction flow.",
        analogy: "A matching app that connects kids who have extra toys they want to rent out with kids who want to rent them, without going to a toy store.",
        takeaway: "Lenders earn higher interest than bank savings, and borrowers get cheaper loans."
      }
    ],
    quiz: {
      question: "What is IP (Intellectual Property) Risk in crowdfunding?",
      options: [
        "The risk that you won't get your money back.",
        "The risk that the website goes offline.",
        "The risk that a competitor copies your public product idea and builds it faster.",
        "The risk that the currency drops in value."
      ],
      answer: 2,
      explanation: "IP Risk means putting your ideas online allows others to copy them before you launch."
    }
  },
  {
    id: 10,
    title: "Lecture 10: Blockchain Basics",
    description: "The technology behind Bitcoin. How block structures and distributed ledgers make fraud impossible.",
    concepts: [
      {
        name: "Distributed Ledger",
        definition: "A record book (ledger) of transactions that is shared and synchronized across many computers (nodes) in a network, rather than held on one central server.",
        jargon: "Node: Any computer connected to the blockchain network.",
        analogy: "A group chat where everyone has the complete history of all messages on their own phones, rather than one person holding the chat history.",
        takeaway: "Because everyone has a copy, there is no single database for hackers to attack."
      },
      {
        name: "Immutable",
        definition: "Unchangeable. Once data is written inside a block on the blockchain, it cannot be modified or deleted.",
        jargon: "Tamperproof: Resistant to alteration.",
        analogy: "Carving a message into a stone block with permanent marker. You cannot erase it or scribble over it.",
        takeaway: "Immutability builds absolute trust because history cannot be rewritten."
      },
      {
        name: "Block & Chain",
        definition: "A Block is a digital package of transaction data. When a block is full, it is locked and linked to the previous block using cryptography, forming a Chain.",
        jargon: "Hash: A unique mathematical string generated by a formula.",
        analogy: "Think of shipping containers. You pack boxes (transactions) into a container (block). Once full, you lock it and chain it to the previous container.",
        takeaway: "Each block contains the 'fingerprint' of the previous one, so they are locked in order."
      },
      {
        name: "Cryptographic Hash",
        definition: "A mathematical function that turns any input data into a fixed-length string of characters. If you change even one letter in the input, the output hash changes completely.",
        jargon: "One-way function: Easy to compute in one direction, but impossible to reverse.",
        analogy: "A unique jigsaw puzzle connector. If you alter the shape of the puzzle piece slightly, it will no longer fit with the next piece, and the whole puzzle line breaks.",
        takeaway: "Hashes are used to chain blocks together and detect any attempt to alter past data."
      }
    ],
    quiz: {
      question: "What does the word 'Immutable' mean in the context of Blockchain?",
      options: [
        "Slow to load.",
        "Unchangeable; records cannot be modified or deleted once written.",
        "Owned by a single big bank.",
        "Encrypted with a secret password."
      ],
      answer: 1,
      explanation: "Immutable means once written, it can never be changed or deleted."
    }
  },
  {
    id: 11,
    title: "Lecture 11: Financial Inclusion & P2P Regulation",
    description: "Bringing banking to the unbanked. Microloans, alternative credit scores, and M-Pesa.",
    concepts: [
      {
        name: "Financial Inclusion",
        definition: "Helping people who are excluded from the traditional banking system gain access to basic, safe financial services like savings accounts, cheap loans, and insurance.",
        jargon: "Unbanked: People who do not have an account at a bank or financial institution.",
        analogy: "Making sure every kid at school has a library card, so everyone can borrow books to learn, not just the kids whose parents are rich.",
        takeaway: "Access to banking helps poor families save safely and escape poverty traps."
      },
      {
        name: "M-Pesa",
        definition: "A famous mobile money service launched in Kenya. It lets users deposit, withdraw, and transfer money using simple text messages on basic non-smart mobile phones.",
        jargon: "Mobile money: Digital value stored on a SIM card network.",
        analogy: "Using your phone's prepaid call credits like digital coins to buy snacks or send money to your family, which they can swap for cash at a local shop.",
        takeaway: "M-Pesa used local shopkeepers as 'agents' to cash in/out, skipping the need for bank branches."
      },
      {
        name: "Alternative Credit Scoring",
        definition: "Checking how reliable a borrower is by looking at non-traditional data (like mobile phone top-ups, utility bill payments, and social footprints) instead of traditional bank credit histories.",
        jargon: "Credit Bureau: A company that collects credit info and rates borrowers.",
        analogy: "Your teacher deciding to trust you with a gold star badge because you always clean up your desk and return pencils on time, even if you don't have a report card yet.",
        takeaway: "This allows unbanked people to get small business loans for the first time."
      },
      {
        name: "Microloans (Microfinance)",
        definition: "Tiny loans (often as small as $20 to $100) given to poor street vendors, farmers, or craftspeople to buy tools or stock and start earning a livelihood.",
        jargon: "Collateral: An asset (like a house or car) that a borrower must promise to give up if they can't pay back a loan.",
        analogy: "Lending your classmate $5 to buy seeds to start a lemonade stand, which they pay back after selling the juice.",
        takeaway: "Microfinance focuses on empowering small entrepreneurs without requiring house/land collateral."
      }
    ],
    quiz: {
      question: "How does M-Pesa help unbanked people in Kenya transfer money?",
      options: [
        "By building physical branches in every village.",
        "By using simple SMS text messages on basic mobile phones, supported by local shop agents.",
        "By requiring everyone to buy expensive smartphones.",
        "By using gold coins."
      ],
      answer: 1,
      explanation: "M-Pesa uses basic SMS text messaging networks and local shopkeepers acting as agents to cash in and out."
    }
  },
  {
    id: 12,
    title: "Lecture 12: Blockchain Features & Consensus",
    description: "How a network of strangers agrees on the truth. Proof of Work versus Proof of Stake.",
    concepts: [
      {
        name: "Decentralization",
        definition: "Structuring a network so that control and decision-making are spread out among all computers in the network, rather than held by one central authority (like a bank or government).",
        jargon: "Single point of failure: A part of a system that, if it fails, stops the entire system from working.",
        analogy: "A playground game where the kids agree on the rules together, instead of having a teacher direct every single move. If the teacher leaves, the game still goes on.",
        takeaway: "Decentralized networks continue running even if half of the computers crash or get hacked."
      },
      {
        name: "Consensus Mechanism",
        definition: "The set of mathematical rules and checks that computers in a decentralized network follow to agree on which transactions are valid and should be added to the blockchain.",
        jargon: "Consensus: A general agreement among a group.",
        analogy: "A classroom vote. Everyone follows the rule that the game with the most votes wins, and everyone agrees to play that game.",
        takeaway: "Consensus prevents double-spending and ensures everyone's ledger copy stays identical."
      },
      {
        name: "Proof of Work (PoW)",
        definition: "A consensus method where computers (miners) compete to solve extremely hard math puzzles. The first to solve it gets to validate the block and earn new coins. It is super secure but consumes massive amounts of electricity.",
        jargon: "Crypto mining: The process of verifying transactions and earning new coins using computational power.",
        analogy: "A math sprint. The teacher writes a very hard math problem on the board. 30 students race to solve it. The first student to shout out the correct answer gets a gold star and gets to write the next sentence in the class diary.",
        takeaway: "PoW is the original mechanism used by Bitcoin and requires specialized computers."
      },
      {
        name: "Proof of Stake (PoS)",
        definition: "An energy-efficient consensus method where validators lock up their own coins as collateral (stake). The network randomly selects a validator based on the amount staked. If they cheat, they lose their staked coins.",
        jargon: "Staking: Locking up digital assets to support network security.",
        analogy: "A raffle. Instead of solving a puzzle, you buy raffle tickets (stake). The more tickets you hold, the higher your chance of being chosen to write in the class diary. If you write a lie, the teacher throws away your tickets.",
        takeaway: "PoS is modern, fast, and uses 99.9% less electricity than Proof of Work."
      }
    ],
    quiz: {
      question: "What is the main drawback of the Proof of Work (PoW) consensus mechanism?",
      options: [
        "It is not secure.",
        "It uses massive amounts of electricity and is slow.",
        "It is too cheap to run.",
        "It doesn't require any computers."
      ],
      answer: 1,
      explanation: "Proof of Work requires computers to run at 100% capacity to solve puzzles, consuming huge amounts of power globally."
    }
  },
  {
    id: 13,
    title: "Lecture 13: Blockchain Applications & Challenges",
    description: "Going beyond cryptocurrency. Supply chains, digital IDs, land deeds, and the scalability problem.",
    concepts: [
      {
        name: "Supply Chain Tracking",
        definition: "Using blockchain to record every step of a product's journey, from where raw materials are mined, to the factory, the cargo ship, and finally the retail store shelf.",
        jargon: "Provenance: The chronology of the ownership, custody or location of an object.",
        analogy: "A magical luggage tag on your teddy bear that shows you exactly where the cotton was grown, which factory stitched the ears, which ship carried it, and which store shelf it sat on.",
        takeaway: "This allows customers to scan a QR code and verify if organic food or luxury items are genuine."
      },
      {
        name: "Self-Sovereign Identity (SSI)",
        definition: "A digital ID that you own and control completely, allowing you to share only necessary details (like proving you are over 18) without using central giants like Google or Facebook.",
        jargon: "Credential: An attestation of qualification or authority.",
        analogy: "A special card in your wallet that says 'Verified Student' but hides your home address, phone number, and name, so people only see what they need to see.",
        takeaway: "SSI protects privacy by keeping your identity data on your device, not a corporate server."
      },
      {
        name: "Land Registry",
        definition: "Recording land ownership deeds on a blockchain. This prevents corrupt officials or scammers from changing ownership records or selling the same plot of land to two different people.",
        jargon: "Title deed: A legal document proving ownership of property.",
        analogy: "A giant map of the neighborhood carved in stone in the public square. Everyone can see who owns which yard, and no one can sneakily redraw the borders at night.",
        takeaway: "It eliminates land ownership disputes and reduces corruption in registry offices."
      },
      {
        name: "Scalability",
        definition: "The capability of a network to handle a high volume of transactions quickly as it grows.",
        jargon: "Transactions Per Second (TPS): The speed metric of a payment network.",
        analogy: "A single-lane walking bridge (Bitcoin which does 7 transactions per second) versus a 10-lane highway (Visa which processes 50,000 transactions per second).",
        takeaway: "Scalability is the biggest challenge blockchain faces before it can replace global payment networks."
      }
    ],
    quiz: {
      question: "How can Blockchain improve Supply Chain Management?",
      options: [
        "By making products fly faster.",
        "By recording every step of a product's journey on an unchangeable ledger to prove authenticity.",
        "By replacing physical shipping containers with digital ones.",
        "By printing money for logistics companies."
      ],
      answer: 1,
      explanation: "Blockchain provides an unchangeable trail showing exactly where a product was manufactured and shipped."
    }
  }
];

// Combine all concepts into a flat glossary list
const allConcepts = [];
lecturesData.forEach(lecture => {
  lecture.concepts.forEach(concept => {
    allConcepts.push({
      ...concept,
      lectureId: lecture.id,
      lectureTitle: lecture.title
    });
  });
});

allConcepts.sort((a, b) => a.name.localeCompare(b.name));
""";

# ----------------- HTML TEMPLATE -----------------
html_content = """<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Fintech Study Hub 🎓 Learn Fintech like a 12-Year-Old</title>
    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Outfit:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <div class="app-container">
        <!-- Sidebar -->
        <aside class="sidebar" id="sidebar">
            <div class="sidebar-header">
                <div class="logo-area">
                    <span class="logo-icon">🎓</span>
                    <div>
                        <h1>FinTech Hub</h1>
                        <p>For Curious Minds</p>
                    </div>
                </div>
                <button class="mobile-close" id="mobileCloseBtn">&times;</button>
            </div>
            
            <nav class="sidebar-nav">
                <div class="nav-section-title">Lecture Notes</div>
                <ul class="lecture-list" id="lectureList">
                    <!-- Lecture list will be injected by JavaScript -->
                </ul>
                
                <div class="nav-section-title">Reference</div>
                <ul class="utility-list">
                    <li class="nav-item" id="navGlossary" onclick="switchTab('glossary')">
                        <span class="nav-icon">📖</span>
                        <span class="nav-text">Interactive Glossary</span>
                    </li>
                    <li class="nav-item" id="navCheatSheet" onclick="switchTab('cheatsheet')">
                        <span class="nav-icon">⚡</span>
                        <span class="nav-text">Visual Cheat Sheet</span>
                    </li>
                </ul>
            </nav>
        </aside>
        
        <!-- Main Content Area -->
        <main class="main-content">
            <!-- Topbar Header -->
            <header class="topbar">
                <div class="topbar-left">
                    <button class="menu-toggle" id="menuToggleBtn">
                        <span class="hamburger"></span>
                    </button>
                    <div class="search-box">
                        <span class="search-icon">🔍</span>
                        <input type="text" id="searchInput" placeholder="Search concepts (e.g. blockchain, UPI)..." oninput="handleSearch(this.value)">
                    </div>
                </div>
                <div class="topbar-right">
                    <button class="theme-toggle" id="themeToggleBtn" onclick="toggleTheme()" title="Toggle Theme">
                        <span class="theme-icon-dark">🌙</span>
                        <span class="theme-icon-light">☀️</span>
                    </button>
                </div>
            </header>
            
            <!-- Dashboard Content Container -->
            <div class="content-body">
                <!-- Welcome/Search Results Banner -->
                <div id="searchResultsBanner" class="search-banner hidden">
                    <h2>Search Results</h2>
                    <p id="searchCount">Found 0 matches</p>
                </div>

                <!-- LECTURE NOTES VIEW -->
                <section id="lectureView" class="view-section">
                    <div class="lecture-header-card">
                        <span class="lecture-badge" id="lectureBadge">Lecture 1</span>
                        <h2 class="lecture-title-display" id="lectureTitleDisplay">Lecture Title</h2>
                        <p class="lecture-desc-display" id="lectureDescDisplay">Lecture Description goes here.</p>
                    </div>
                    
                    <div class="section-title">Key Concepts & Analogies</div>
                    <div class="concept-grid" id="conceptGrid">
                        <!-- Concepts cards injected by JS -->
                    </div>
                    
                    <!-- Quiz Widget -->
                    <div class="quiz-section-container">
                        <div class="section-title">Check Your Understanding! 🧠</div>
                        <div class="quiz-card" id="quizCard">
                            <div class="quiz-q-num">Quick Quiz</div>
                            <h3 class="quiz-question" id="quizQuestion">Question text?</h3>
                            <div class="quiz-options" id="quizOptions">
                                <!-- Option buttons injected by JS -->
                            </div>
                            <div class="quiz-feedback hidden" id="quizFeedback">
                                <div class="feedback-title" id="feedbackTitle">Correct! 🎉</div>
                                <p class="feedback-expl" id="feedbackExpl">Explanation goes here.</p>
                            </div>
                        </div>
                    </div>
                </section>
                
                <!-- GLOSSARY VIEW -->
                <section id="glossaryView" class="view-section hidden">
                    <div class="view-header">
                        <h2>Interactive Glossary</h2>
                        <p>Every tech term from all lectures, explained simply.</p>
                    </div>
                    
                    <div class="glossary-alphabet-bar" id="alphabetBar">
                        <!-- Letters injected by JS -->
                    </div>
                    
                    <div class="glossary-list" id="glossaryList">
                        <!-- Glossary terms injected by JS -->
                    </div>
                </section>
                
                <!-- CHEAT SHEET VIEW -->
                <section id="cheatsheetView" class="view-section hidden">
                    <div class="view-header">
                        <h2>Visual Cheat Sheet ⚡</h2>
                        <p>Quick side-by-side breakdowns of important fintech concepts.</p>
                    </div>
                    
                    <div class="comparison-grid">
                        <!-- Card 1: Traditional vs Fintech -->
                        <div class="comparison-card">
                            <h3>🏦 Traditional Banks vs. 📱 Fintech</h3>
                            <div class="table-responsive">
                                <table class="comp-table">
                                    <thead>
                                        <tr>
                                            <th>Feature</th>
                                            <th>Traditional Banks</th>
                                            <th>Fintech</th>
                                        </tr>
                                    </thead>
                                    <tbody>
                                        <tr>
                                            <td><strong>Speed</strong></td>
                                            <td>Slow (requires branch visits, paper signatures, 2-3 day clearances)</td>
                                            <td>Instant (done on your phone in seconds)</td>
                                        </tr>
                                        <tr>
                                            <td><strong>Cost</strong></td>
                                            <td>High (paying for bank buildings, safes, staff salary raises fees)</td>
                                            <td>Low/Free (runs on cloud software, cutting intermediate fees)</td>
                                        </tr>
                                        <tr>
                                            <td><strong>Hours</strong></td>
                                            <td>9 AM to 4 PM (closed on holidays and Sundays)</td>
                                            <td>24/7/365 (always open, always running)</td>
                                        </tr>
                                        <tr>
                                            <td><strong>Middlemen</strong></td>
                                            <td>Many intermediaries (clearing houses, networks, brokers)</td>
                                            <td>Direct (uses smart algorithms, cutting out the middlemen)</td>
                                        </tr>
                                    </tbody>
                                </table>
                            </div>
                        </div>
                        
                        <!-- Card 2: PoW vs PoS -->
                        <div class="comparison-card">
                            <h3>⛏️ Proof of Work vs. 🥩 Proof of Stake</h3>
                            <div class="table-responsive">
                                <table class="comp-table">
                                    <thead>
                                        <tr>
                                            <th>Feature</th>
                                            <th>Proof of Work (PoW)</th>
                                            <th>Proof of Stake (PoS)</th>
                                        </tr>
                                    </thead>
                                    <tbody>
                                        <tr>
                                            <td><strong>How it Decides</strong></td>
                                            <td>A high-speed math sprint (computers race to solve puzzles)</td>
                                            <td>A random raffle (odds are based on locked collateral/stake)</td>
                                        </tr>
                                        <tr>
                                            <td><strong>Energy Use</strong></td>
                                            <td>Huge (consumes massive electricity running heavy hardware)</td>
                                            <td>Extremely low (uses 99.9% less energy, runs on standard devices)</td>
                                        </tr>
                                        <tr>
                                            <td><strong>Rewards</strong></td>
                                            <td>First miner to solve receives newly minted block coins</td>
                                            <td>Chosen validator receives network transaction fees</td>
                                        </tr>
                                        <tr>
                                            <td><strong>Cheating Penalty</strong></td>
                                            <td>Wasted electricity and hardware time</td>
                                            <td>Losing your staked collateral coins (slashed stake)</td>
                                        </tr>
                                    </tbody>
                                </table>
                            </div>
                        </div>

                        <!-- Card 3: Debit vs Credit -->
                        <div class="comparison-card">
                            <h3>💳 Debit Cards vs. 💳 Credit Cards</h3>
                            <div class="table-responsive">
                                <table class="comp-table">
                                    <thead>
                                        <tr>
                                            <th>Feature</th>
                                            <th>Debit Cards</th>
                                            <th>Credit Cards</th>
                                        </tr>
                                    </thead>
                                    <tbody>
                                        <tr>
                                            <td><strong>Money Source</strong></td>
                                            <td>Your own savings (directly pulled from your bank account)</td>
                                            <td>Borrowed money (a bank loan up to a set credit limit)</td>
                                        </tr>
                                        <tr>
                                            <td><strong>Debt Risk</strong></td>
                                            <td>Low (you can only spend what you actually have)</td>
                                            <td>High (if not paid back at month-end, interest builds up)</td>
                                        </tr>
                                        <tr>
                                            <td><strong>Guarantees</strong></td>
                                            <td>Standard bank guarantees</td>
                                            <td>High buyer protection (reversals if seller scammed you)</td>
                                        </tr>
                                    </tbody>
                                </table>
                            </div>
                        </div>
                    </div>
                </section>
            </div>
        </main>
    </div>
    
    <script src="script.js"></script>
</body>
</html>
"""

# ----------------- CSS STYLESHEET -----------------
css_content = """/* CSS Design System for Fintech Lecture Notes */

:root {
    /* Color Palette - Dark First (Harmonious HSL) */
    --bg-app: #0f172a;
    --bg-sidebar: #1e293b;
    --bg-card: #1e293b;
    --bg-card-hover: #334155;
    --text-main: #f8fafc;
    --text-muted: #94a3b8;
    --border-color: #334155;
    
    --primary: #8b5cf6; /* Electric Violet */
    --primary-glow: rgba(139, 92, 246, 0.15);
    --secondary: #3b82f6; /* Neon Blue */
    --accent: #10b981; /* Success Green */
    --warning: #f59e0b; /* Amber */
    --danger: #ef4444;
    
    --shadow: 0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -2px rgb(0 0 0 / 0.1);
    --shadow-md: 0 10px 15px -3px rgb(0 0 0 / 0.1), 0 4px 6px -4px rgb(0 0 0 / 0.1);
    
    --transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    --font-heading: 'Outfit', sans-serif;
    --font-body: 'Inter', sans-serif;
}

[data-theme="light"] {
    /* Light Mode Adjustments */
    --bg-app: #f8fafc;
    --bg-sidebar: #ffffff;
    --bg-card: #ffffff;
    --bg-card-hover: #f1f5f9;
    --text-main: #0f172a;
    --text-muted: #64748b;
    --border-color: #e2e8f0;
    --shadow: 0 4px 6px -1px rgb(0 0 0 / 0.05), 0 2px 4px -2px rgb(0 0 0 / 0.05);
    --shadow-md: 0 10px 15px -3px rgb(0 0 0 / 0.05), 0 4px 6px -4px rgb(0 0 0 / 0.05);
    --primary-glow: rgba(124, 58, 237, 0.1);
}

* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

body {
    background-color: var(--bg-app);
    color: var(--text-main);
    font-family: var(--font-body);
    font-size: 15px;
    line-height: 1.6;
    overflow-x: hidden;
    transition: background-color 0.3s, color 0.3s;
}

/* App Container Layout */
.app-container {
    display: flex;
    min-height: 100vh;
    width: 100vw;
}

/* Sidebar Styling */
.sidebar {
    width: 280px;
    background-color: var(--bg-sidebar);
    border-right: 1px solid var(--border-color);
    display: flex;
    flex-direction: column;
    flex-shrink: 0;
    transition: transform 0.3s var(--transition), background-color 0.3s, border-color 0.3s;
    z-index: 100;
}

.sidebar-header {
    padding: 24px;
    border-bottom: 1px solid var(--border-color);
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.logo-area {
    display: flex;
    align-items: center;
    gap: 12px;
}

.logo-icon {
    font-size: 28px;
}

.logo-area h1 {
    font-family: var(--font-heading);
    font-size: 18px;
    font-weight: 800;
    background: linear-gradient(135deg, var(--primary), var(--secondary));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.logo-area p {
    font-size: 11px;
    color: var(--text-muted);
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.mobile-close {
    display: none;
    background: none;
    border: none;
    color: var(--text-main);
    font-size: 28px;
    cursor: pointer;
}

.sidebar-nav {
    flex-grow: 1;
    overflow-y: auto;
    padding: 20px 12px;
}

.nav-section-title {
    font-family: var(--font-heading);
    font-size: 11px;
    font-weight: 700;
    text-transform: uppercase;
    color: var(--text-muted);
    letter-spacing: 1.5px;
    padding: 12px;
    margin-top: 16px;
}

.lecture-list, .utility-list {
    list-style: none;
}

.nav-item {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 10px 12px;
    border-radius: 8px;
    cursor: pointer;
    margin-bottom: 4px;
    color: var(--text-muted);
    font-weight: 500;
    transition: var(--transition);
}

.nav-item:hover {
    color: var(--text-main);
    background-color: var(--bg-card-hover);
}

.nav-item.active {
    color: var(--text-main);
    background-color: var(--primary-glow);
    border-left: 3px solid var(--primary);
    font-weight: 600;
}

.nav-icon {
    font-size: 16px;
}

.nav-text {
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    font-size: 13.5px;
}

/* Main Content Area */
.main-content {
    flex-grow: 1;
    display: flex;
    flex-direction: column;
    height: 100vh;
    overflow-y: auto;
}

/* Topbar Header */
.topbar {
    height: 70px;
    padding: 0 32px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    border-bottom: 1px solid var(--border-color);
    background-color: var(--bg-sidebar);
    transition: background-color 0.3s, border-color 0.3s;
}

.topbar-left {
    display: flex;
    align-items: center;
    gap: 16px;
    flex-grow: 0.5;
}

.menu-toggle {
    display: none;
    background: none;
    border: none;
    cursor: pointer;
    width: 24px;
    height: 24px;
    position: relative;
}

.hamburger {
    display: block;
    width: 20px;
    height: 2px;
    background-color: var(--text-main);
    position: absolute;
    top: 11px;
    left: 2px;
    transition: var(--transition);
}

.hamburger::before, .hamburger::after {
    content: '';
    display: block;
    width: 20px;
    height: 2px;
    background-color: var(--text-main);
    position: absolute;
    transition: var(--transition);
}

.hamburger::before { top: -6px; }
.hamburger::after { top: 6px; }

.search-box {
    display: flex;
    align-items: center;
    gap: 10px;
    background-color: var(--bg-app);
    border: 1px solid var(--border-color);
    padding: 8px 16px;
    border-radius: 20px;
    width: 100%;
    max-width: 400px;
    transition: var(--transition);
}

.search-box:focus-within {
    border-color: var(--primary);
    box-shadow: 0 0 0 2px var(--primary-glow);
}

.search-box input {
    background: none;
    border: none;
    color: var(--text-main);
    font-family: var(--font-body);
    font-size: 13.5px;
    outline: none;
    width: 100%;
}

.theme-toggle {
    background: none;
    border: 1px solid var(--border-color);
    padding: 8px;
    border-radius: 50%;
    cursor: pointer;
    color: var(--text-main);
    display: flex;
    align-items: center;
    justify-content: center;
    transition: var(--transition);
}

.theme-toggle:hover {
    border-color: var(--primary);
    background-color: var(--bg-card-hover);
}

[data-theme="dark"] .theme-icon-light { display: none; }
[data-theme="light"] .theme-icon-dark { display: none; }

/* Content Body */
.content-body {
    padding: 32px;
    max-width: 1200px;
    width: 100%;
    margin: 0 auto;
    flex-grow: 1;
}

.search-banner {
    background: linear-gradient(135deg, var(--primary-glow), rgba(59, 130, 246, 0.05));
    border: 1px solid var(--border-color);
    padding: 16px 24px;
    border-radius: 12px;
    margin-bottom: 24px;
}

.search-banner h2 {
    font-family: var(--font-heading);
    font-size: 18px;
    margin-bottom: 4px;
}

.search-banner p {
    color: var(--text-muted);
}

.hidden {
    display: none !important;
}

/* Lecture Header Card */
.lecture-header-card {
    background: linear-gradient(135deg, rgba(139, 92, 246, 0.1), rgba(59, 130, 246, 0.05));
    border: 1px solid var(--border-color);
    border-radius: 16px;
    padding: 32px;
    margin-bottom: 32px;
    position: relative;
    overflow: hidden;
}

.lecture-badge {
    background-color: var(--primary);
    color: #ffffff;
    padding: 4px 12px;
    border-radius: 12px;
    font-size: 11px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1px;
    display: inline-block;
    margin-bottom: 12px;
}

.lecture-title-display {
    font-family: var(--font-heading);
    font-size: 28px;
    font-weight: 800;
    margin-bottom: 12px;
}

.lecture-desc-display {
    color: var(--text-muted);
    font-size: 15px;
    max-width: 800px;
}

.section-title {
    font-family: var(--font-heading);
    font-size: 18px;
    font-weight: 700;
    margin-bottom: 20px;
    display: flex;
    align-items: center;
    gap: 8px;
}

.section-title::after {
    content: '';
    flex-grow: 1;
    height: 1px;
    background-color: var(--border-color);
    margin-left: 12px;
}

/* Concept Cards Grid */
.concept-grid {
    display: grid;
    grid-template-columns: 1fr;
    gap: 24px;
    margin-bottom: 40px;
}

.concept-card {
    background-color: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: 12px;
    padding: 24px;
    box-shadow: var(--shadow);
    transition: var(--transition);
}

.concept-card:hover {
    transform: translateY(-4px);
    border-color: var(--primary);
    box-shadow: var(--shadow-md);
}

.concept-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 16px;
}

.concept-name {
    font-family: var(--font-heading);
    font-size: 18px;
    font-weight: 700;
    color: var(--primary);
}

.concept-lecture-ref {
    font-size: 11px;
    color: var(--text-muted);
    background-color: var(--bg-card-hover);
    padding: 2px 8px;
    border-radius: 4px;
}

.concept-definition {
    font-size: 14.5px;
    margin-bottom: 16px;
    color: var(--text-main);
}

/* Jargon Alert post-it block */
.jargon-alert {
    background-color: rgba(245, 158, 11, 0.08);
    border-left: 3px solid var(--warning);
    padding: 12px 16px;
    border-radius: 0 8px 8px 0;
    margin-bottom: 16px;
    font-size: 13.5px;
}

.jargon-alert strong {
    color: var(--warning);
    font-weight: 600;
}

.jargon-text {
    color: var(--text-main);
    opacity: 0.9;
}

/* Everyday Analogy Card */
.analogy-box {
    background: linear-gradient(135deg, rgba(59, 130, 246, 0.08), rgba(59, 130, 246, 0.02));
    border: 1px dashed var(--secondary);
    border-radius: 8px;
    padding: 16px;
    font-size: 14px;
}

.analogy-header {
    display: flex;
    align-items: center;
    gap: 8px;
    margin-bottom: 8px;
    font-weight: 600;
    color: var(--secondary);
}

/* Key takeaway bubble */
.takeaway-bubble {
    margin-top: 16px;
    padding-top: 12px;
    border-top: 1px solid var(--border-color);
    font-size: 12.5px;
    color: var(--text-muted);
    font-style: italic;
}

/* Quiz Card Styling */
.quiz-card {
    background-color: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: 12px;
    padding: 32px;
    box-shadow: var(--shadow);
}

.quiz-q-num {
    color: var(--primary);
    font-weight: 700;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 8px;
}

.quiz-question {
    font-family: var(--font-heading);
    font-size: 18px;
    margin-bottom: 20px;
}

.quiz-options {
    display: grid;
    grid-template-columns: 1fr;
    gap: 12px;
    margin-bottom: 24px;
}

.option-btn {
    text-align: left;
    padding: 14px 20px;
    background-color: var(--bg-app);
    border: 1px solid var(--border-color);
    color: var(--text-main);
    font-family: var(--font-body);
    font-size: 14px;
    border-radius: 8px;
    cursor: pointer;
    transition: var(--transition);
}

.option-btn:hover {
    border-color: var(--primary);
    background-color: var(--bg-card-hover);
}

.option-btn.correct {
    background-color: rgba(16, 185, 129, 0.15);
    border-color: var(--accent);
    color: #10b981;
    font-weight: 600;
}

.option-btn.wrong {
    background-color: rgba(239, 68, 68, 0.15);
    border-color: var(--danger);
    color: #ef4444;
}

.quiz-feedback {
    background-color: var(--bg-card-hover);
    border-radius: 8px;
    padding: 16px 20px;
    border-left: 4px solid var(--primary);
    animation: slideIn 0.3s ease-out;
}

.feedback-title {
    font-weight: 700;
    font-size: 15px;
    margin-bottom: 6px;
    color: var(--text-main);
}

.feedback-expl {
    font-size: 13.5px;
    color: var(--text-muted);
}

/* Glossary View */
.view-header {
    margin-bottom: 28px;
}

.view-header h2 {
    font-family: var(--font-heading);
    font-size: 28px;
    font-weight: 800;
    margin-bottom: 6px;
}

.view-header p {
    color: var(--text-muted);
}

.glossary-alphabet-bar {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 28px;
}

.letter-btn {
    background: none;
    border: 1px solid var(--border-color);
    color: var(--text-muted);
    font-family: var(--font-heading);
    font-weight: 600;
    width: 32px;
    height: 32px;
    border-radius: 4px;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: var(--transition);
}

.letter-btn:hover, .letter-btn.active {
    border-color: var(--primary);
    background-color: var(--primary-glow);
    color: var(--text-main);
}

.glossary-list {
    display: flex;
    flex-direction: column;
    gap: 20px;
}

/* Cheat Sheet View Tables */
.comparison-grid {
    display: flex;
    flex-direction: column;
    gap: 32px;
}

.comparison-card {
    background-color: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: 12px;
    padding: 24px;
    box-shadow: var(--shadow);
}

.comparison-card h3 {
    font-family: var(--font-heading);
    font-size: 18px;
    margin-bottom: 16px;
}

.table-responsive {
    overflow-x: auto;
}

.comp-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 13.5px;
    text-align: left;
}

.comp-table th, .comp-table td {
    padding: 12px 16px;
    border-bottom: 1px solid var(--border-color);
}

.comp-table th {
    font-family: var(--font-heading);
    font-weight: 700;
    color: var(--primary);
    background-color: var(--bg-app);
}

.comp-table tbody tr:hover {
    background-color: var(--bg-card-hover);
}

/* Animations */
@keyframes slideIn {
    from {
        opacity: 0;
        transform: translateY(10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Responsive Breakpoints */
@media (max-width: 992px) {
    .sidebar {
        position: fixed;
        left: 0;
        top: 0;
        bottom: 0;
        transform: translateX(-100%);
    }
    
    .sidebar.open {
        transform: translateX(0);
    }
    
    .mobile-close {
        display: block;
    }
    
    .menu-toggle {
        display: block;
    }
}

@media (max-width: 576px) {
    .content-body {
        padding: 16px;
    }
    
    .topbar {
        padding: 0 16px;
    }
    
    .lecture-header-card {
        padding: 20px;
    }
}
"""

# ----------------- JS INTERACTIVE SCRIPT -----------------
# We attach the core logic to the js_content from above.
script_js_content = js_content + """
// UI Logic Implementation

let activeTab = 'lecture'; // 'lecture', 'glossary', 'cheatsheet'
let activeLectureId = 1;
let currentSearch = '';

// DOM Elements
const sidebar = document.getElementById('sidebar');
const menuToggleBtn = document.getElementById('menuToggleBtn');
const mobileCloseBtn = document.getElementById('mobileCloseBtn');
const lectureList = document.getElementById('lectureList');
const conceptGrid = document.getElementById('conceptGrid');
const searchInput = document.getElementById('searchInput');
const searchResultsBanner = document.getElementById('searchResultsBanner');
const searchCount = document.getElementById('searchCount');

// Views
const lectureView = document.getElementById('lectureView');
const glossaryView = document.getElementById('glossaryView');
const cheatsheetView = document.getElementById('cheatsheetView');

// Init
window.addEventListener('DOMContentLoaded', () => {
  // Load saved theme
  const savedTheme = localStorage.getItem('theme') || 'dark';
  document.documentElement.setAttribute('data-theme', savedTheme);
  
  // Render sidebar menu
  renderSidebar();
  
  // Load Lecture 1 by default
  loadLecture(1);
  
  // Mobile menu hooks
  menuToggleBtn.addEventListener('click', () => sidebar.classList.add('open'));
  mobileCloseBtn.addEventListener('click', () => sidebar.classList.remove('open'));
  
  // Render Glossary
  renderGlossary();
  renderAlphabetBar();
});

// Render Sidebar Lecture Items
function renderSidebar() {
  lectureList.innerHTML = '';
  lecturesData.forEach(lecture => {
    const li = document.createElement('li');
    li.className = `nav-item ${lecture.id === activeLectureId ? 'active' : ''}`;
    li.id = `nav-lec-${lecture.id}`;
    li.onclick = () => {
      loadLecture(lecture.id);
      sidebar.classList.remove('open'); // Close on mobile
    };
    
    // Extracted number
    const num = lecture.title.match(/\\d+/)[0];
    
    li.innerHTML = `
      <span class="nav-icon">📖</span>
      <span class="nav-text">Lec ${num}: ${lecture.title.split(': ')[1]}</span>
    `;
    lectureList.appendChild(li);
  });
}

// Load Lecture Content
function loadLecture(id) {
  activeTab = 'lecture';
  activeLectureId = id;
  
  // Show/Hide views
  lectureView.classList.remove('hidden');
  glossaryView.classList.add('hidden');
  cheatsheetView.classList.add('hidden');
  searchResultsBanner.classList.add('hidden');
  
  // Reset Search field
  searchInput.value = '';
  
  // Update sidebar active classes
  document.querySelectorAll('.nav-item').forEach(el => el.classList.remove('active'));
  document.getElementById(`nav-lec-${id}`).classList.add('active');
  
  const lecture = lecturesData.find(l => l.id === id);
  if (!lecture) return;
  
  // Update Badge and Headers
  document.getElementById('lectureBadge').innerText = `Lecture ${id}`;
  document.getElementById('lectureTitleDisplay').innerText = lecture.title;
  document.getElementById('lectureDescDisplay').innerText = lecture.description;
  
  // Populate Concepts Grid
  renderConcepts(lecture.concepts);
  
  // Populate Quiz Widget
  loadQuiz(lecture.quiz);
}

// Render Concept Cards Grid
function renderConcepts(concepts) {
  conceptGrid.innerHTML = '';
  concepts.forEach(concept => {
    const card = document.createElement('div');
    card.className = 'concept-card';
    
    card.innerHTML = `
      <div class="concept-header">
        <h3 class="concept-name">${concept.name}</h3>
        ${concept.lectureTitle ? `<span class="concept-lecture-ref">${concept.lectureTitle.split(': ')[0]}</span>` : ''}
      </div>
      <p class="concept-definition">${concept.definition}</p>
      
      <div class="jargon-alert">
        <strong>Jargon Alert 🚨:</strong> <span class="jargon-text">${concept.jargon}</span>
      </div>
      
      <div class="analogy-box">
        <div class="analogy-header">💡 Everyday Analogy:</div>
        <p>${concept.analogy}</p>
      </div>
      
      <div class="takeaway-bubble">
        <strong>Takeaway:</strong> ${concept.takeaway}
      </div>
    `;
    conceptGrid.appendChild(card);
  });
}

// Load Quiz Widget
function loadQuiz(quiz) {
  const quizFeedback = document.getElementById('quizFeedback');
  quizFeedback.classList.add('hidden');
  
  document.getElementById('quizQuestion').innerText = quiz.question;
  const optionsDiv = document.getElementById('quizOptions');
  optionsDiv.innerHTML = '';
  
  quiz.options.forEach((option, idx) => {
    const btn = document.createElement('button');
    btn.className = 'option-btn';
    btn.innerText = option;
    btn.onclick = () => checkAnswer(idx, quiz.answer, quiz.explanation, btn);
    optionsDiv.appendChild(btn);
  });
}

// Check Quiz Answer
function checkAnswer(selectedIdx, correctIdx, explanation, btn) {
  const buttons = document.querySelectorAll('.option-btn');
  buttons.forEach(b => {
    b.disabled = true; // Lock after choice
    b.classList.remove('correct', 'wrong');
  });
  
  const feedbackDiv = document.getElementById('quizFeedback');
  const feedbackTitle = document.getElementById('feedbackTitle');
  const feedbackExpl = document.getElementById('feedbackExpl');
  
  if (selectedIdx === correctIdx) {
    btn.classList.add('correct');
    feedbackTitle.innerText = "Correct Choice! 🎉 Awesome job!";
    feedbackTitle.style.color = "var(--accent)";
  } else {
    btn.classList.add('wrong');
    buttons[correctIdx].classList.add('correct');
    feedbackTitle.innerText = "Not quite! 💡 Learn from this:";
    feedbackTitle.style.color = "var(--danger)";
  }
  
  feedbackExpl.innerText = explanation;
  feedbackDiv.classList.remove('hidden');
}

// Switch Utility Tabs (Glossary / Cheat Sheet)
function switchTab(tabName) {
  activeTab = tabName;
  
  // Update sidebar active state
  document.querySelectorAll('.nav-item').forEach(el => el.classList.remove('active'));
  
  if (tabName === 'glossary') {
    document.getElementById('navGlossary').classList.add('active');
    lectureView.classList.add('hidden');
    cheatsheetView.classList.add('hidden');
    glossaryView.classList.remove('hidden');
    searchResultsBanner.classList.add('hidden');
    searchInput.value = '';
    renderGlossary();
  } else if (tabName === 'cheatsheet') {
    document.getElementById('navCheatSheet').classList.add('active');
    lectureView.classList.add('hidden');
    glossaryView.classList.add('hidden');
    cheatsheetView.classList.remove('hidden');
    searchResultsBanner.classList.add('hidden');
    searchInput.value = '';
  }
}

// Render Alphabet Bar for Glossary
function renderAlphabetBar() {
  const bar = document.getElementById('alphabetBar');
  bar.innerHTML = '';
  
  // All letters
  const letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split('');
  
  // Add All
  const allBtn = document.createElement('button');
  allBtn.className = 'letter-btn active';
  allBtn.innerText = 'All';
  allBtn.onclick = () => filterGlossaryByLetter('All', allBtn);
  bar.appendChild(allBtn);
  
  letters.forEach(letter => {
    const hasTerms = allConcepts.some(c => c.name.toUpperCase().startsWith(letter));
    if (hasTerms) {
      const btn = document.createElement('button');
      btn.className = 'letter-btn';
      btn.innerText = letter;
      btn.onclick = () => filterGlossaryByLetter(letter, btn);
      bar.appendChild(btn);
    }
  });
}

function filterGlossaryByLetter(letter, btn) {
  document.querySelectorAll('.letter-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  
  const items = document.querySelectorAll('.glossary-card');
  items.forEach(item => {
    const name = item.querySelector('.concept-name').innerText;
    if (letter === 'All' || name.toUpperCase().startsWith(letter)) {
      item.classList.remove('hidden');
    } else {
      item.classList.add('hidden');
    }
  });
}

// Render Glossary Items
function renderGlossary(filterText = '') {
  const glossaryList = document.getElementById('glossaryList');
  glossaryList.innerHTML = '';
  
  const filtered = allConcepts.filter(c => {
    const search = filterText.toLowerCase();
    return c.name.toLowerCase().includes(search) || c.definition.toLowerCase().includes(search);
  });
  
  if (filtered.length === 0) {
    glossaryList.innerHTML = '<p style="color: var(--text-muted); text-align: center; padding: 32px;">No glossary terms found matching your query.</p>';
    return;
  }
  
  filtered.forEach(concept => {
    const card = document.createElement('div');
    card.className = 'concept-card glossary-card';
    
    card.innerHTML = `
      <div class="concept-header">
        <h3 class="concept-name">${concept.name}</h3>
        <span class="concept-lecture-ref" style="cursor: pointer" onclick="loadLecture(${concept.lectureId})">
          ${concept.lectureTitle.split(': ')[0]}
        </span>
      </div>
      <p class="concept-definition">${concept.definition}</p>
      
      <div class="jargon-alert">
        <strong>Jargon Alert 🚨:</strong> <span class="jargon-text">${concept.jargon}</span>
      </div>
      
      <div class="analogy-box">
        <div class="analogy-header">💡 Everyday Analogy:</div>
        <p>${concept.analogy}</p>
      </div>
      
      <div class="takeaway-bubble">
        <strong>Takeaway:</strong> ${concept.takeaway}
      </div>
    `;
    glossaryList.appendChild(card);
  });
}

// Handle Global Search as-you-type
function handleSearch(query) {
  currentSearch = query;
  
  if (!query.trim()) {
    searchResultsBanner.classList.add('hidden');
    if (activeTab === 'lecture') {
      loadLecture(activeLectureId);
    } else if (activeTab === 'glossary') {
      renderGlossary();
    }
    return;
  }
  
  // Perform Search across all concepts
  const searchResults = allConcepts.filter(c => {
    const s = query.toLowerCase();
    return c.name.toLowerCase().includes(s) || c.definition.toLowerCase().includes(s) || c.analogy.toLowerCase().includes(s);
  });
  
  // Show search banner
  searchResultsBanner.classList.remove('hidden');
  searchCount.innerText = `Found ${searchResults.length} concept match${searchResults.length === 1 ? '' : 'es'}`;
  
  // Show search tab contents in main panel
  lectureView.classList.remove('hidden');
  glossaryView.classList.add('hidden');
  cheatsheetView.classList.add('hidden');
  
  document.getElementById('lectureBadge').innerText = `Search Results`;
  document.getElementById('lectureTitleDisplay').innerText = `Matches for "${query}"`;
  document.getElementById('lectureDescDisplay').innerText = "Double click on the badges inside the cards to jump to their original lecture notes.";
  
  // Render search concept cards
  renderConcepts(searchResults);
  
  // Hide Quiz
  document.querySelector('.quiz-section-container').classList.add('hidden');
}

// Toggle Dark / Light Theme
function toggleTheme() {
  const currentTheme = document.documentElement.getAttribute('data-theme');
  const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
  document.documentElement.setAttribute('data-theme', newTheme);
  localStorage.setItem('theme', newTheme);
}
""";

# ----------------- PYTHON SCRIPT DUMP -----------------
# We write the files to disk.
print("Writing files...")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

with open(css_path, "w", encoding="utf-8") as f:
    f.write(css_content)

with open(js_path, "w", encoding="utf-8") as f:
    f.write(script_js_content)

print("Fintech notes generation completed successfully!")
