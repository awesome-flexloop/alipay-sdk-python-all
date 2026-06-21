#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TourTicketInfo import TourTicketInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportTourTicketSyncModel(AlipayModel):
    scenic_id: Optional[str] = None
    ticket_info_list: Optional[List[TourTicketInfo]] = None
