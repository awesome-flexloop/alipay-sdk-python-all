#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SkuCodeStatusParam import SkuCodeStatusParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalItemstatusByskucodeModifyModel(AlipayModel):
    sku_info_list: Optional[List[SkuCodeStatusParam]] = None
    store_code: Optional[str] = None
