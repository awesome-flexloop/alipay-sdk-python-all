#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandEcoIotQueryModel(AlipayModel):
    out_biz_nos: Optional[str] = None
    page_num: Optional[str] = None
    sn: Optional[str] = None
