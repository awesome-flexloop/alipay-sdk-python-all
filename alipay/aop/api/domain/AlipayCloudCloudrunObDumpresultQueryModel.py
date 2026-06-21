#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudrunObDumpresultQueryModel(AlipayModel):
    env: Optional[str] = None
    instance_id: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    status_list: Optional[str] = None
    user_name_list: Optional[str] = None
