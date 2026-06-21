#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenOpenbizmocktoolsCreateModel(AlipayModel):
    action_type: Optional[str] = None
    allow_sign_types: Optional[str] = None
    app_name: Optional[str] = None
    app_number: Optional[str] = None
    application_type: Optional[str] = None
    charset_type: Optional[str] = None
    encrypt_type: Optional[str] = None
    env: Optional[str] = None
    gateway_url: Optional[str] = None
    group_id: Optional[str] = None
    header: Optional[str] = None
    interface_name: Optional[str] = None
    isv_app_id: Optional[str] = None
    load_test: Optional[str] = None
    mock_config: Optional[str] = None
    notify_fields: Optional[str] = None
    notify_triggers: Optional[str] = None
    oid: Optional[str] = None
    open_id: Optional[str] = None
    operation_type: Optional[str] = None
    outputs: Optional[str] = None
    package_code: Optional[str] = None
    pid: Optional[str] = None
    protocol: Optional[str] = None
    public_key: Optional[str] = None
    query: Optional[str] = None
    return_url_address: Optional[str] = None
    scope: Optional[str] = None
    secret_key: Optional[str] = None
    signature_type: Optional[str] = None
    status: Optional[str] = None
    sub_tag: Optional[str] = None
    subscribe_type: Optional[str] = None
    test_url: Optional[str] = None
    timeout: Optional[str] = None
    uid: Optional[str] = None
    use_encrypt: Optional[str] = None
    user_id: Optional[str] = None
    version_no: Optional[str] = None
