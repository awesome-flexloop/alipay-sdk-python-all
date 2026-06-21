#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TemplateEInfoDTO import TemplateEInfoDTO
from alipay.aop.api.domain.TemplateOperationDTO import TemplateOperationDTO
from alipay.aop.api.domain.TemplateProfitDTO import TemplateProfitDTO
from alipay.aop.api.domain.TemplateRemindDTO import TemplateRemindDTO
from alipay.aop.api.domain.TemplateSecondaryOperationDTO import TemplateSecondaryOperationDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateEvoucherDTO(AlipayModel):
    einfo: Optional[TemplateEInfoDTO] = None
    end_date: Optional[str] = None
    operations: Optional[List[TemplateOperationDTO]] = None
    pass_sub_type: Optional[str] = None
    product: Optional[str] = None
    profit: Optional[TemplateProfitDTO] = None
    remind_info: Optional[TemplateRemindDTO] = None
    secondary_operation: Optional[TemplateSecondaryOperationDTO] = None
    start_date: Optional[str] = None
    title: Optional[str] = None
    type: Optional[str] = None
