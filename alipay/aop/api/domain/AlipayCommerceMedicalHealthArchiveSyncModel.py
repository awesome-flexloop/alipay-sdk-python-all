#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ContentData import ContentData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHealthArchiveSyncModel(AlipayModel):
    content_data: Optional[ContentData] = None
    data_source: Optional[str] = None
    data_type: Optional[str] = None
    open_id: Optional[str] = None
    sync_status: Optional[str] = None
    sync_type: Optional[str] = None
    task_id: Optional[str] = None
    user_id: Optional[str] = None
