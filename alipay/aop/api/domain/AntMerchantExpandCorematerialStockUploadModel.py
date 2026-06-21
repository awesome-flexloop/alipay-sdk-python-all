#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CoreMaterialStockData import CoreMaterialStockData
from alipay.aop.api.domain.CoreMaterialStockDetail import CoreMaterialStockDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandCorematerialStockUploadModel(AlipayModel):
    stock_data_list: Optional[List[CoreMaterialStockData]] = None
    stock_detail_list: Optional[List[CoreMaterialStockDetail]] = None
    upload_batch_no: Optional[str] = None
    upload_type: Optional[str] = None
