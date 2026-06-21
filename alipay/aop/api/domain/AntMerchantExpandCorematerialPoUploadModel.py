#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CoreMaterialPoData import CoreMaterialPoData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandCorematerialPoUploadModel(AlipayModel):
    po_data_list: Optional[List[CoreMaterialPoData]] = None
    supplier_id: Optional[str] = None
    supplier_name: Optional[str] = None
    upload_type: Optional[str] = None
