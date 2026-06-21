#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExternalSyncRequest import ExternalSyncRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppCommunityExternalbillsyncUploadModel(AlipayModel):
    community_short_name: Optional[str] = None
    external_sync_list: Optional[List[ExternalSyncRequest]] = None
