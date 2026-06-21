#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PharmacistVO(AlipayModel):
    app_store_code: Optional[str] = None
    channel: Optional[str] = None
    pharmacist_code: Optional[str] = None
    pharmacist_name: Optional[str] = None
    pharmacist_status: Optional[str] = None
    seller_id: Optional[str] = None
