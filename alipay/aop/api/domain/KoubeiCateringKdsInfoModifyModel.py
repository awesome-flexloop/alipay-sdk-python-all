#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KdsInfoModel import KdsInfoModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringKdsInfoModifyModel(AlipayModel):
    kds_info_model_list: Optional[List[KdsInfoModel]] = None
