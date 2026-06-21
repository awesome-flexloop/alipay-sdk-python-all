#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MstDataSyncServiceEntity import MstDataSyncServiceEntity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInspectCreateModel(AlipayModel):
    biz_type: Optional[str] = None
    creator: Optional[str] = None
    data_from_type: Optional[str] = None
    is_sync_check: Optional[str] = None
    out_biz_no: Optional[str] = None
    service_list: Optional[List[MstDataSyncServiceEntity]] = None
