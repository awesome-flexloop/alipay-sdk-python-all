#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MongoRollbackTaskHistory(AlipayModel):
    archive_time: Optional[str] = None
    create_time: Optional[str] = None
    history_id: Optional[str] = None
    status: Optional[str] = None
