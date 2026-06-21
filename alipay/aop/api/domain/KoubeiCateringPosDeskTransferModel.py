#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeskAreaEntity import DeskAreaEntity
from alipay.aop.api.domain.SortDeskParam import SortDeskParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringPosDeskTransferModel(AlipayModel):
    sort_area: Optional[List[DeskAreaEntity]] = None
    sort_desk: Optional[List[SortDeskParam]] = None
