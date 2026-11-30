require_relative "boot"
require "rails"
require "action_controller/railtie"
require "active_record/railtie"
Bundler.require(*Rails.groups)

module TemplateApp
  class Application < Rails::Application
    config.load_defaults 8.1
    config.api_only = true
    config.eager_load = ENV["RAILS_ENV"] == "production"
    config.secret_key_base = ENV.fetch("SECRET_KEY_BASE")
    config.logger = ActiveSupport::Logger.new($stdout)
  end
end
