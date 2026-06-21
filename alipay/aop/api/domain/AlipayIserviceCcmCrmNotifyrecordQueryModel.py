#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmCrmNotifyrecordQueryModel(AlipayModel):
    current_page: Optional[str] = None
    data_id: Optional[str] = None
    form_code: Optional[str] = None
    page_size: Optional[str] = None
    tenant_id: Optional[str] = None
