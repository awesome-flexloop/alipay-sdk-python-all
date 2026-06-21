#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PosDishModel import PosDishModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringPosDishSyncModel(AlipayModel):
    pos_dish_model: Optional[PosDishModel] = None
