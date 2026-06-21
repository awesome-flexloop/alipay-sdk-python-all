#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LinkedMallItemBaseSku import LinkedMallItemBaseSku
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalPromoBenefitModifyModel(AlipayModel):
    category_id: Optional[str] = None
    category_name: Optional[str] = None
    item_action: Optional[str] = None
    item_id: Optional[str] = None
    item_title: Optional[str] = None
    main_pic_url: Optional[str] = None
    open_id: Optional[str] = None
    sku_list: Optional[List[LinkedMallItemBaseSku]] = None
    user_id: Optional[str] = None
