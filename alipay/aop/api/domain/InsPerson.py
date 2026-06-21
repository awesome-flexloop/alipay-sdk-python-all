#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsPerson(AlipayModel):
    address: Optional[str] = None
    area_code: Optional[str] = None
    birthday: Optional[str] = None
    biz_data: Optional[str] = None
    cert_effective_date: Optional[str] = None
    cert_expiration_date: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    channel_user_id: Optional[str] = None
    channel_user_open_id: Optional[str] = None
    channel_user_source: Optional[str] = None
    email: Optional[str] = None
    gender: Optional[str] = None
    identity_type: Optional[str] = None
    nationality: Optional[str] = None
    open_id: Optional[str] = None
    phone: Optional[str] = None
    pronounce_name: Optional[str] = None
    user_id: Optional[str] = None
