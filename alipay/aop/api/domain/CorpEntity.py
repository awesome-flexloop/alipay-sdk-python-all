#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CorpEntity(AlipayModel):
    agent_cert_name: Optional[str] = None
    agent_cert_no: Optional[str] = None
    alipay_account: Optional[str] = None
    corp_code: Optional[str] = None
    corp_name: Optional[str] = None
    corp_type: Optional[str] = None
    legal_cert_name: Optional[str] = None
    legal_cert_no: Optional[str] = None
    notify_email: Optional[str] = None
    notify_name: Optional[str] = None
    user_id: Optional[str] = None
