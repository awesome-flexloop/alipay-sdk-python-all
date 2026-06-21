#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmLcsLcsserversSaveModel(AlipayModel):
    add_type: Optional[str] = None
    ccs_instance_id: Optional[str] = None
    server_ids: Optional[str] = None
