#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ValidationRule import ValidationRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JFExportInputFieldModel(AlipayModel):
    data_type: Optional[str] = None
    default_value: Optional[str] = None
    field_name: Optional[str] = None
    field_tips: Optional[str] = None
    field_title: Optional[str] = None
    field_type: Optional[str] = None
    gmt_modified: Optional[str] = None
    mode_type: Optional[str] = None
    priority: Optional[str] = None
    regexp_rules: Optional[List[ValidationRule]] = None
