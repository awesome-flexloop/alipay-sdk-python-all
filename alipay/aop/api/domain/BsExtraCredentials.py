#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BsExtraCredentials(AlipayModel):
    brand_id: Optional[str] = None
    brand_name: Optional[str] = None
    merchant_confirmation_letter: Optional[str] = None
    power_bank: Optional[str] = None
    power_bank_img: Optional[str] = None
    store_id: Optional[str] = None
    supply_isv_contact_phone_no: Optional[str] = None
    supply_isv_leads_level: Optional[str] = None
