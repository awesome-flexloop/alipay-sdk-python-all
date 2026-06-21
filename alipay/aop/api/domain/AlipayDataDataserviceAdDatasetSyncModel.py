#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdDatasetSyncModel(AlipayModel):
    biz_token: Optional[str] = None
    data_id: Optional[str] = None
    data_name: Optional[str] = None
    data_src_type: Optional[str] = None
    data_table_name: Optional[str] = None
    data_type: Optional[str] = None
    principal_id: Optional[str] = None
    principal_tag: Optional[str] = None
    status: Optional[str] = None
    user_unique_type: Optional[str] = None
