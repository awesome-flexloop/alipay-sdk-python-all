#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TiansuoIsvBindVO import TiansuoIsvBindVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandIndirectTiansuoBindModel(AlipayModel):
    tiansuo_isv_bind_list: Optional[List[TiansuoIsvBindVO]] = None
