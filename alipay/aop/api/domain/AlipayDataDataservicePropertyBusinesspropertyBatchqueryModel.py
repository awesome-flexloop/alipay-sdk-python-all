#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataservicePropertyBusinesspropertyBatchqueryModel(AlipayModel):
    business_profile_id: Optional[str] = None
    business_property_ids: Optional[str] = None
    column_guid: Optional[str] = None
    property_name: Optional[str] = None
    status: Optional[str] = None
    table_guid: Optional[str] = None
