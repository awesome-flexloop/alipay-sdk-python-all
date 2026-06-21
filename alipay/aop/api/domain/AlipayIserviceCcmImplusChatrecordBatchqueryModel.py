#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmImplusChatrecordBatchqueryModel(AlipayModel):
    ccs_instance_id: Optional[str] = None
    cid: Optional[str] = None
    cursor_id: Optional[str] = None
    direction: Optional[str] = None
    end_id: Optional[str] = None
    page_size: Optional[str] = None
