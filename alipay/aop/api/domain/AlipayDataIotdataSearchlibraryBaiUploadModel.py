#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataIotdataSearchlibraryBaiUploadModel(AlipayModel):
    account_id: Optional[str] = None
    biz_id: Optional[str] = None
    company_id: Optional[str] = None
    content_id: Optional[str] = None
    entity_data: Optional[str] = None
    entity_desc: Optional[str] = None
    entity_hash: Optional[str] = None
    entity_type: Optional[str] = None
    entity_url: Optional[str] = None
    entity_vector: Optional[str] = None
    ex_1: Optional[str] = None
    ex_2: Optional[str] = None
    ex_3: Optional[str] = None
    ex_4: Optional[str] = None
    ex_5: Optional[str] = None
    time_stamp: Optional[str] = None
