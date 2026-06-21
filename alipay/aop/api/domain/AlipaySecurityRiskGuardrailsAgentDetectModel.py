#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Agentproperties import Agentproperties
from alipay.aop.api.domain.GuardrailsContent import GuardrailsContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskGuardrailsAgentDetectModel(AlipayModel):
    agent_code: Optional[str] = None
    agent_properties: Optional[Agentproperties] = None
    app_code: Optional[str] = None
    business_data_id: Optional[str] = None
    business_name: Optional[str] = None
    business_node: Optional[str] = None
    business_sub_scene: Optional[str] = None
    check_contents: Optional[List[GuardrailsContent]] = None
