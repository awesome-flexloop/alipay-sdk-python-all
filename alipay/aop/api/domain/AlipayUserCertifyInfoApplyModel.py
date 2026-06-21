#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserCertifyInfoApplyModel(AlipayModel):
    agent_auth_letter_picture: Optional[str] = None
    agent_cert_card_assist_picture: Optional[str] = None
    agent_cert_card_info_picture: Optional[str] = None
    agent_cert_expired_date: Optional[str] = None
    agent_cert_no: Optional[str] = None
    agent_cert_type: Optional[str] = None
    agent_name: Optional[str] = None
    biz_from: Optional[str] = None
    contact_mobile: Optional[str] = None
    legal_cert_card_assist_picture: Optional[str] = None
    legal_cert_card_info_picture: Optional[str] = None
    legal_cert_expired_date: Optional[str] = None
    legal_cert_no: Optional[str] = None
    legal_cert_type: Optional[str] = None
    legal_name: Optional[str] = None
    open_id: Optional[str] = None
    org_address: Optional[str] = None
    org_business_scope: Optional[str] = None
    org_city: Optional[str] = None
    org_country: Optional[str] = None
    org_main_cert_expired_date: Optional[str] = None
    org_main_cert_no: Optional[str] = None
    org_main_cert_picture: Optional[str] = None
    org_name: Optional[str] = None
    org_province: Optional[str] = None
    org_type: Optional[str] = None
    register_capital: Optional[str] = None
    remit_check: Optional[str] = None
    user_id: Optional[str] = None
