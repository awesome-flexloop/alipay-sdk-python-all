#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UnionCodeExtendParam(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    channel_id: Optional[str] = None
    city: Optional[str] = None
    client_ip: Optional[str] = None
    code_create_time: Optional[str] = None
    country: Optional[str] = None
    exhibit_role: Optional[str] = None
    exhibit_role_cert_no: Optional[str] = None
    exhibit_role_cert_type: Optional[str] = None
    exhibit_role_name: Optional[str] = None
    machine_type: Optional[str] = None
    province: Optional[str] = None
    user_name: Optional[str] = None
