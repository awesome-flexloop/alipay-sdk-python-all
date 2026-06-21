#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RentServiceTicketReceiverAddressInfoDTO import RentServiceTicketReceiverAddressInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentServiceTicketInfo(AlipayModel):
    address_info: Optional[RentServiceTicketReceiverAddressInfoDTO] = None
    biz_main_status: Optional[str] = None
    biz_sub_status: Optional[str] = None
    create_time: Optional[str] = None
    service_ticket_id: Optional[str] = None
    type: Optional[str] = None
