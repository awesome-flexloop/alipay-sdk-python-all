#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantNtooldataDayQueryModel(AlipayModel):
    device_id_list: Optional[str] = None
    device_type: Optional[str] = None
    metrics_date: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    smid_list: Optional[str] = None
