#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.NotifyFieldExt import NotifyFieldExt
from alipay.aop.api.domain.NotifyTriggerExt import NotifyTriggerExt
from alipay.aop.api.domain.OutputExt import OutputExt
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExterfaceExt(AlipayModel):
    notify_field_ext: Optional[List[NotifyFieldExt]] = None
    notify_trigger_ext: Optional[List[NotifyTriggerExt]] = None
    output_ext: Optional[List[OutputExt]] = None
