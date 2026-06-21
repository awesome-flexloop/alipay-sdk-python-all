#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ComponentDTO(AlipayModel):
    enable_edit: Optional[str] = None
    exp: Optional[str] = None
    exp_return_type: Optional[str] = None
    id: Optional[str] = None
    name: Optional[str] = None
    placeholder: Optional[str] = None
    readonly: Optional[str] = None
    ref: Optional[str] = None
    required: Optional[str] = None
    size: Optional[str] = None
    src_content: Optional[str] = None
    type: Optional[str] = None
    uk: Optional[str] = None
    value: Optional[str] = None
    version_no: Optional[str] = None
