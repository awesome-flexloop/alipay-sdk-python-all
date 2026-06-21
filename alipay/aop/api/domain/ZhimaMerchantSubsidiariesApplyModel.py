#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaMerchantSubsidiariesApplyModel(AlipayModel):
    pid: Optional[str] = None
    service_id: Optional[str] = None
    smid: Optional[str] = None
    sub_merchant_contact_number: Optional[str] = None
    sub_merchant_jump_link: Optional[str] = None
    sub_merchant_logo_url: Optional[str] = None
    sub_merchant_name: Optional[str] = None
    sub_pid: Optional[str] = None
