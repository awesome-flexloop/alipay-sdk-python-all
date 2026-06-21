#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.KbdishGroupInfo import KbdishGroupInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringDishGroupSyncModel(AlipayModel):
    kb_dish_group: Optional[KbdishGroupInfo] = None
    syn_type: Optional[str] = None
