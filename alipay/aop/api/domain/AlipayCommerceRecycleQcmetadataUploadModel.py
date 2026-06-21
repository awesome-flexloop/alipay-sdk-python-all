#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecycleQcMetadata import RecycleQcMetadata
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleQcmetadataUploadModel(AlipayModel):
    file_id: Optional[str] = None
    metadata_list: Optional[List[RecycleQcMetadata]] = None
