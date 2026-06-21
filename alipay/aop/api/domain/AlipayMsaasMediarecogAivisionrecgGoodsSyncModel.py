#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogAivisionrecgGoodsSyncModel(AlipayModel):
    goods_data_file_url: Optional[str] = None
    isv_id: Optional[str] = None
    isv_name: Optional[str] = None
    merchant_id: Optional[str] = None
    merchant_name: Optional[str] = None
