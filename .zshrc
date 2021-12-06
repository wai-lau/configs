bindkey -e
bindkey -r "^V"
# load dev, but only if present and the shell is interactive
if [[ -f /opt/dev/dev.sh ]] && [[ $- == *i* ]]; then
  source /opt/dev/dev.sh
fi

[ -f ~/.fzf.zsh ] && source ~/.fzf.zsh
# eval "$(shadowenv init zsh)"

export PATH=/usr/local/bin:$PATH

alias pip='pip3'
alias python='python3'
alias tags='ctags -R --exclude=.git --exclude=node_modules --exclude=.dev --exclude=app/assets/javascripts -o'
alias vim!='sudo vim'
alias kk='kctx'
alias kc='kubectl config current-context'

alias colocon='vim ~/.vim/bundle/vim-colorschemes/colors'
alias alacon='vim ~/.config/alacritty/alacritty.yml'

v () {
  if [[ $# -eq 0 ]]
  then
    vim
  else
    dev cd $* && vim
  fi
}

f () {
  dev cd $* && ls -G
}

alias snapfind='k get pods | grep snapshot | awk '\''{print $1}'\'''
alias snap='k exec -it $(snapfind) -- sh --login'
alias dc='docker-compose'
alias d='docker'

export XDG_CONFIG_HOME=~/.config
export EDITOR=/usr/bin/vim
export SKIP_RAILGUN_CHECK=1
alias k=kubectl
alias g=git
autoload -U compinit && compinit
zmodload -i zsh/complist

bindkey "\e[3~" delete-char
alias "dev testall"="source dev.sh && TERM=color dev test SUITE=all"
export GOPATH=/Users/me
export FZF_DEFAULT_COMMAND="find . -path '*/\.*' -type d -prune -o -type f -print -o -type l -print 2> /dev/null | sed s/^..//"

HISTFILE=~/.zsh_history
HISTSIZE=100000
SAVEHIST=100000
setopt appendhistory

# The next line updates PATH for the Google Cloud SDK.
if [ -f '/Users/me/Downloads/google-cloud-sdk/path.zsh.inc' ]; then . '/Users/me/Downloads/google-cloud-sdk/path.zsh.inc'; fi

# The next line enables shell command completion for gcloud.
if [ -f '/Users/me/Downloads/google-cloud-sdk/completion.zsh.inc' ]; then . '/Users/me/Downloads/google-cloud-sdk/completion.zsh.inc'; fi


export PATH=$GOPATH/bin:$PATH

export PATH="/usr/local/opt/openssl@1.1/bin:$PATH"
alias ls='ls -G'
export PATH="/usr/local/sbin:$PATH"
export PATH="/usr/local/Caskroom/google-cloud-sdk/latest/google-cloud-sdk/bin:$PATH"

export LDFLAGS="-L/usr/local/opt/openssl@1.1/lib"
export CPPFLAGS="-I/usr/local/opt/openssl@1.1/include"
export PKG_CONFIG_PATH="PKG_CONFIG_PATH:/usr/local/opt/openssl@1.1/lib/pkgconfig"

if [ -e /Users/me/.nix-profile/etc/profile.d/nix.sh ]; then . /Users/me/.nix-profile/etc/profile.d/nix.sh; fi # added by Nix installer

[[ -f /opt/dev/sh/chruby/chruby.sh ]] && type chruby >/dev/null 2>&1 || chruby () { source /opt/dev/sh/chruby/chruby.sh; chruby "$@"; }

[[ -x /usr/local/bin/brew ]] && eval $(/usr/local/bin/brew shellenv)

[[ -x /opt/homebrew/bin/brew ]] && eval $(/opt/homebrew/bin/brew shellenv)

PROMPT='%F{blue}%1~ >%F{white}%F{bold} '
