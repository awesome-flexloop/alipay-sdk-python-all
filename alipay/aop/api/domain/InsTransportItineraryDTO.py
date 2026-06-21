#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsOpenUserDTO import InsOpenUserDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsTransportItineraryDTO(AlipayModel):
    end_address: Optional[str] = None
    end_city: Optional[str] = None
    end_station: Optional[str] = None
    end_time: Optional[str] = None
    itinerary_order_no: Optional[str] = None
    passenger: Optional[InsOpenUserDTO] = None
    seq: Optional[str] = None
    start_address: Optional[str] = None
    start_city: Optional[str] = None
    start_station: Optional[str] = None
    start_time: Optional[str] = None
    transport_mode: Optional[str] = None
    transport_no: Optional[str] = None
