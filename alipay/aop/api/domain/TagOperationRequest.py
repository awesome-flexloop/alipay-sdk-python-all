#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TagOperationRequest(AlipayModel):
    domain_table_key: Optional[str] = None
    operation_code: Optional[str] = None
    operator: Optional[str] = None
    resource_id: Optional[str] = None
    tag_api_name_list: Optional[str] = None
