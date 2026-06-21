#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbAdvertContentPasswordModify(AlipayModel):
    background_img_id: Optional[str] = None
    brand_name: Optional[str] = None
    password: Optional[str] = None
    voucher_logo_id: Optional[str] = None
