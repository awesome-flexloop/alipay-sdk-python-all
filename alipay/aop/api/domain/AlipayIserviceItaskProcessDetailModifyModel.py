#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExtendFieldInfo import ExtendFieldInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceItaskProcessDetailModifyModel(AlipayModel):
    app_name: Optional[str] = None
    attachment: Optional[str] = None
    exapp_name: Optional[str] = None
    exsystem_department_id: Optional[str] = None
    exsystem_department_name: Optional[str] = None
    exsystem_operate: Optional[str] = None
    exsystem_operator_comment: Optional[str] = None
    exsystem_operator_id: Optional[str] = None
    exsystem_operator_name: Optional[str] = None
    extend_field_infos: Optional[List[ExtendFieldInfo]] = None
    process_no: Optional[str] = None
    process_template_code: Optional[str] = None
    process_unique_id: Optional[str] = None
