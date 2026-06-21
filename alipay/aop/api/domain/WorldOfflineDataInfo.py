#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.WorldTicketType import WorldTicketType
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WorldOfflineDataInfo(AlipayModel):
    auth_mode: Optional[str] = None
    available_ticket_types: Optional[List[WorldTicketType]] = None
    cert_type: Optional[str] = None
    config: Optional[str] = None
    data_from: Optional[str] = None
    expire_time: Optional[str] = None
    offline_data: Optional[str] = None
    private_key: Optional[str] = None
    qrcode: Optional[str] = None
    script_mac: Optional[str] = None
    script_name: Optional[str] = None
    script_type: Optional[str] = None
    upload_raw_code: Optional[str] = None
    use_script: Optional[str] = None
