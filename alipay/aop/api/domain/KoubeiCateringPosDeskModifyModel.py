#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DeskEntity import DeskEntity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringPosDeskModifyModel(AlipayModel):
    pos_desk: Optional[DeskEntity] = None
