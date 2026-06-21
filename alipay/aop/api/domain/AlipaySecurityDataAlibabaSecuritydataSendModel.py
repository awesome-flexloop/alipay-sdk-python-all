#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityDataAlibabaSecuritydataSendModel(AlipayModel):
    biz_content_value: Optional[str] = None
    biz_id: Optional[str] = None
    ingest_name: Optional[str] = None
    main_target_type: Optional[str] = None
    main_target_value: Optional[str] = None
    open_id: Optional[str] = None
    property: Optional[str] = None
    property_second: Optional[str] = None
    property_third: Optional[str] = None
    risk_type: Optional[str] = None
    scope: Optional[str] = None
    source: Optional[str] = None
    system_name: Optional[str] = None
    table_name: Optional[str] = None
    time: Optional[str] = None
    use_scope: Optional[str] = None
    user_id: Optional[str] = None
