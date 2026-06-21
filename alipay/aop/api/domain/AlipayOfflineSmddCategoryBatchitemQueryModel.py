#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CodeExtBean import CodeExtBean
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineSmddCategoryBatchitemQueryModel(AlipayModel):
    buyer_id: Optional[str] = None
    category_id_list: Optional[str] = None
    code_ext: Optional[CodeExtBean] = None
    shop_id: Optional[str] = None
