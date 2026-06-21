#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExtensionArea import ExtensionArea
from alipay.aop.api.domain.QueryLabelRule import QueryLabelRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QueryExtension(AlipayModel):
    areas: Optional[List[ExtensionArea]] = None
    extension_key: Optional[str] = None
    label_rules: Optional[List[QueryLabelRule]] = None
    status: Optional[str] = None
