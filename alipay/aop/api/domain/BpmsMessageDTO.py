#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AlipmcMetaqMessageOpenMqDTO import AlipmcMetaqMessageOpenMqDTO
from alipay.aop.api.domain.AlipmcProcessInstanceOpenMqDTO import AlipmcProcessInstanceOpenMqDTO
from alipay.aop.api.domain.VariablesOfProcessInstanceOpenMqDTO import VariablesOfProcessInstanceOpenMqDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BpmsMessageDTO(AlipayModel):
    alipmc_metaq_message_open_mq_dto: Optional[AlipmcMetaqMessageOpenMqDTO] = None
    alipmc_process_instance_open_mq_dto: Optional[AlipmcProcessInstanceOpenMqDTO] = None
    platform_code: Optional[str] = None
    variables_of_process_instance_open_mq_dto_list: Optional[List[VariablesOfProcessInstanceOpenMqDTO]] = None
