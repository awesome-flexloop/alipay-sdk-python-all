#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcomLogisticsOrderDTO(AlipayModel):
    company_code: Optional[str] = None
    company_name: Optional[str] = None
    consign_time: Optional[str] = None
    end_time: Optional[str] = None
    logistics_no: Optional[str] = None
    logistics_order_id: Optional[str] = None
    logistics_status: Optional[str] = None
    post_fee: Optional[str] = None
    recipient_address: Optional[str] = None
    recipient_area: Optional[str] = None
    recipient_area_code: Optional[str] = None
    recipient_city: Optional[str] = None
    recipient_full_name: Optional[str] = None
    recipient_mobile_phone: Optional[str] = None
    recipient_phone: Optional[str] = None
    recipient_prov: Optional[str] = None
    recipient_town: Optional[str] = None
    refusal: Optional[str] = None
    sender_address: Optional[str] = None
    sender_area: Optional[str] = None
    sender_area_code: Optional[str] = None
    sender_city: Optional[str] = None
    sender_full_name: Optional[str] = None
    sender_mobile_phone: Optional[str] = None
    sender_phone: Optional[str] = None
    sender_prov: Optional[str] = None
    sender_town: Optional[str] = None
