#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RepairItem import RepairItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsAutoAutoaftermarketInserviceorderNotifyModel(AlipayModel):
    ant_ser_apply_no: Optional[str] = None
    event_time: Optional[str] = None
    extra: Optional[str] = None
    inst_ser_apply_no: Optional[str] = None
    repair_item: Optional[List[RepairItem]] = None
    status: Optional[str] = None
