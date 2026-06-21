#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdAsiadReceiptCreateModel(AlipayModel):
    app_name: Optional[str] = None
    cooperate_mode: Optional[str] = None
    description: Optional[str] = None
    end_time: Optional[str] = None
    fault_action: Optional[str] = None
    fault_effect: Optional[str] = None
    fault_effect_value: Optional[str] = None
    fault_handler: Optional[str] = None
    fault_level: Optional[str] = None
    fault_responsible: Optional[str] = None
    fault_source: Optional[str] = None
    fault_status: Optional[str] = None
    fault_type: Optional[str] = None
    project_name: Optional[str] = None
    request_id: Optional[str] = None
    request_key: Optional[str] = None
    start_time: Optional[str] = None
    tenant_name: Optional[str] = None
    title: Optional[str] = None
