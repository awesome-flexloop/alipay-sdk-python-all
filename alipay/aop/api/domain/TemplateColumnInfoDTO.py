#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MoreInfoDTO import MoreInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateColumnInfoDTO(AlipayModel):
    code: Optional[str] = None
    group_title: Optional[str] = None
    icon_id: Optional[str] = None
    more_info: Optional[MoreInfoDTO] = None
    operate_type: Optional[str] = None
    tag: Optional[str] = None
    title: Optional[str] = None
    value: Optional[str] = None
