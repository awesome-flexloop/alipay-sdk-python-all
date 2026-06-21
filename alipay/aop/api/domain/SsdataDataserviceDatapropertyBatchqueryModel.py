#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SsdataDataserviceDatapropertyBatchqueryModel(AlipayModel):
    action: Optional[str] = None
    action_param: Optional[str] = None
    base: Optional[str] = None
    data_channel: Optional[str] = None
    visit_ac: Optional[str] = None
    visit_biz_line: Optional[str] = None
    visit_bu: Optional[str] = None
