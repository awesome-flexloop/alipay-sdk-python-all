#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecipientSignStatusResultVo(AlipayModel):
    creation_reason: Optional[str] = None
    declined_date_time: Optional[str] = None
    declined_reason: Optional[str] = None
    default_recipient: Optional[str] = None
    delivered_date_time: Optional[str] = None
    delivery_method: Optional[str] = None
    docu_name: Optional[str] = None
    email: Optional[str] = None
    first_name: Optional[str] = None
    full_name: Optional[str] = None
    last_name: Optional[str] = None
    name: Optional[str] = None
    nick_name: Optional[str] = None
    note: Optional[str] = None
    real_name: Optional[str] = None
    recipient_id: Optional[str] = None
    recipient_type: Optional[str] = None
    routing_order: Optional[str] = None
    sent_date_time: Optional[str] = None
    sign_account_no: Optional[str] = None
    signed_date_time: Optional[str] = None
    status: Optional[str] = None
    status_code: Optional[str] = None
    work_no: Optional[str] = None
