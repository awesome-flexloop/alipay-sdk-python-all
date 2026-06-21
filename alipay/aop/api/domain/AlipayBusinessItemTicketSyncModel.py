#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ScenicExtInfo import ScenicExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBusinessItemTicketSyncModel(AlipayModel):
    ext_info: Optional[List[ScenicExtInfo]] = None
    name: Optional[str] = None
    outer_scenic_id: Optional[str] = None
    outer_ticket_id: Optional[str] = None
    partner_id: Optional[str] = None
    pic: Optional[str] = None
    scenic_app_id: Optional[str] = None
    source_system: Optional[str] = None
    status: Optional[str] = None
    ticket_goods_id: Optional[str] = None
    ticket_link: Optional[str] = None
    ticket_modified_time: Optional[str] = None
    ticket_specs: Optional[str] = None
    ticket_type: Optional[str] = None
    update_msg: Optional[str] = None
