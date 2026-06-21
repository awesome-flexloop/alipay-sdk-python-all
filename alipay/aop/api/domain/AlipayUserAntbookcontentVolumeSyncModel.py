#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAntbookcontentVolumeSyncModel(AlipayModel):
    book_id: Optional[str] = None
    create_time: Optional[str] = None
    name: Optional[str] = None
    operate_type: Optional[str] = None
    sort_no: Optional[str] = None
    update_time: Optional[str] = None
    volume_id: Optional[str] = None
