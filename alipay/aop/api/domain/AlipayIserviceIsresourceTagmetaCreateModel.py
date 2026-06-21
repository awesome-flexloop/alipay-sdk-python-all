#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceIsresourceTagmetaCreateModel(AlipayModel):
    name: Optional[str] = None
    tag_code: Optional[str] = None
    tag_level: Optional[str] = None
    tenant_instance_id: Optional[str] = None
    value_comment: Optional[str] = None
    value_type: Optional[str] = None
