#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotSupplierAssetBatchqueryModel(AlipayModel):
    cur_page_num: Optional[str] = None
    keyword: Optional[str] = None
    page_size: Optional[str] = None
    supplier_pid: Optional[str] = None
