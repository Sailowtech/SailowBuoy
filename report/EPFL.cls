
\LoadClass[a4paper,11pt]{article}

%--------------------- Packages ------------------------

\RequirePackage[english]{babel}
\RequirePackage[utf8]{inputenc}
\RequirePackage[T1]{fontenc}
\RequirePackage[section]{placeins}
\RequirePackage{mathtools}
\RequirePackage{siunitx}
\RequirePackage{float}
\RequirePackage{graphicx}
\RequirePackage[justification=centering]{caption}
\RequirePackage{subcaption}
\RequirePackage{wallpaper}
\RequirePackage{nomencl}
\RequirePackage[sorting=none]{biblatex}
\RequirePackage{fancyhdr}
\RequirePackage{url}
\RequirePackage[hidelinks]{hyperref}
\RequirePackage[left=2cm,right=2cm,top=2cm,bottom=2cm]{geometry}
\RequirePackage{amssymb}
\RequirePackage{titlesec}
\RequirePackage{tikz}
\RequirePackage{xcolor}

%--------------------- Titres ------------------------

\titleformat{\section}
  {\fontsize{13}{15}\bfseries}
  {\thesection}{1em}{}

\titleformat{\subsection}
  {\fontsize{11}{14}\bfseries}
  {\thesubsection}{1em}{}

\titleformat{\subsubsection}
  {\normalsize\bfseries}
  {\thesubsubsection}{1em}{}

\titlespacing*{\section}{0pt}{1.2em}{0.6em}
\titlespacing*{\subsection}{0pt}{1em}{0.4em}

%-------------------- Informations rapport ----------------------

\newcommand{\UE}[1]{\renewcommand{\UE}{#1}}
\newcommand{\sujet}[1]{\renewcommand{\sujet}{#1}}
\newcommand{\titre}[1]{\renewcommand{\titre}{#1}}
\newcommand{\enseignant}[1]{\renewcommand{\enseignant}{#1}}
\newcommand{\enseignantassistant}[1]{\renewcommand{\enseignantassistant}{#1}}
\newcommand{\chargeTP}[1]{\renewcommand{\chargeTP}{#1}}
\newcommand{\eleves}[1]{\renewcommand{\eleves}{#1}}

%-------------------- En-têtes ----------------------

\newcommand{\fairemarges}{
\pagestyle{fancy}
\fancyhf{} % efface tous les en-têtes et pieds existants

\setlength{\headheight}{15pt}

\lhead{\includegraphics[scale=0.025]{logo-epfl.png}}
\rhead{}

\lfoot{\UE}
\cfoot{\thepage}
\rfoot{}

\renewcommand{\headrulewidth}{0.4pt}
\renewcommand{\footrulewidth}{0pt}
}

%-------------------- Page de garde ----------------------

\newcommand{\fairepagedegarde}{
\begin{titlepage}
\thispagestyle{empty}
% header: partners on the left, EPFL logo on the right, thin rule below
\noindent
\begin{minipage}[b]{0.7\textwidth}
\raggedright SENSE Lab \& Sailowtech \& Eawag
\end{minipage}%
\hfill
\begin{minipage}[b]{0.25\textwidth}
\raggedleft\includegraphics[height=0.9cm]{logo-epfl.png}
\end{minipage}\\[-0.15cm]
\rule{\textwidth}{0.4pt}
\vspace*{\fill}
\begin{center}
{\LARGE\bfseries \titre\par}
\vspace{1cm}
{\large \eleves\par}
\vspace{1.4cm}
\includegraphics[width=0.85\textwidth,height=10.5cm,keepaspectratio]{images/cover_wide.jpg}\par
\vspace{1.4cm}
{\large
\begin{tabular}{rl}
Supervisor: & \enseignant \\[0.15cm]
Advisor: & \enseignantassistant
\end{tabular}\par}
\vspace{0.8cm}
{\UE \quad$\cdot$\quad \today}
\end{center}
\vspace*{\fill}
\end{titlepage}
}

%-------------------- Table des matières ----------------------

\newcommand{\tabledesmatieres}{
\tableofcontents
\newpage
}

%-------------------- Figures ----------------------

\newcommand{\insererfigure}[4]{
\begin{figure}[ht]
\centering
\includegraphics[height=#2]{#1}
\caption{#3}
\label{fig:#4}
\end{figure}
}
