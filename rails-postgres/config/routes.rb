Rails.application.routes.draw do
  get "/health", to: "health#show"
  get "/ready", to: "health#ready"
  get "/", to: "health#index"
end
