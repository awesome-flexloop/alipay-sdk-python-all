#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceBaseInfo(AlipayModel):
    expense_type: Optional[str] = None
    expense_type_desc: Optional[str] = None
    expense_type_sub_category: Optional[str] = None
    expense_type_sub_category_desc: Optional[str] = None
    order_time: Optional[str] = None
    related_service_id: Optional[str] = None
    service_desc: Optional[str] = None
    service_id: Optional[str] = None
    service_name: Optional[str] = None
    service_order_mode: Optional[str] = None
    service_provider_id: Optional[str] = None
    service_provider_name: Optional[str] = None
    service_type: Optional[str] = None
