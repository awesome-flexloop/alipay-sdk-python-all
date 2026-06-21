#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SkuCodeMappingParam import SkuCodeMappingParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalSkuCodeModifyModel(AlipayModel):
    sku_code_mapping_list: Optional[List[SkuCodeMappingParam]] = None
    store_code: Optional[str] = None
