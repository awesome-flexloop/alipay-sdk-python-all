#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZftSubMerchantOrder(AlipayModel):
    app_pre_auth: Optional[str] = None
    apply_time: Optional[str] = None
    apply_type: Optional[str] = None
    card_alias_no: Optional[str] = None
    external_id: Optional[str] = None
    face_pre_auth: Optional[str] = None
    fk_audit: Optional[str] = None
    fk_audit_memo: Optional[str] = None
    is_face_limit: Optional[str] = None
    kz_audit: Optional[str] = None
    kz_audit_memo: Optional[str] = None
    merchant_name: Optional[str] = None
    order_id: Optional[str] = None
    reason: Optional[str] = None
    safe_binding_logon_id: Optional[str] = None
    smid: Optional[str] = None
    status: Optional[str] = None
    sub_confirm: Optional[str] = None
    sub_sign_qr_code_url: Optional[str] = None
    sub_sign_short_chain_url: Optional[str] = None
