from lark import Transformer

class LdfTransformer(Transformer):
    # pylint: disable=missing-function-docstring,no-self-use,too-many-public-methods,unused-argument
    """
    Transforms the LDF grammar into a Python dictionary
    """

    def parse_integer(self, value: str):
        pass

    def parse_real_or_integer(self, value: str):
        pass

    def ldf_identifier(self, tree):
        pass

    def ldf_version(self, tree):
        pass

    def ldf_integer(self, tree):
        pass

    def ldf_float(self, tree):
        pass

    def ldf_channel_name(self, tree):
        # This gets rid of quote marks
        pass

    def start(self, tree):
        pass

    def ldf(self, tree):
        pass

    def header_lin_description_file(self, tree):
        pass

    def header_protocol_version(self, tree):
        pass

    def header_language_version(self, tree):
        pass

    def header_speed(self, tree):
        pass

    def header_channel(self, tree):
        pass

    def header_file_revision(self, tree):
        pass

    def header_sig_byte_order_big_endian(self, tree):
        pass

    def header_sig_byte_order_little_endian(self, tree):
        pass

    def nodes(self, tree):
        pass

    def nodes_master(self, tree):
        pass

    def nodes_slaves(self, tree):
        pass

    def node_compositions(self, tree):
        pass

    def node_compositions_configuration(self, tree):
        pass

    def node_compositions_composite(self, tree):
        pass

    def signals(self, tree):
        pass

    def signal_definition(self, tree):
        pass

    def signal_default_value(self, tree):
        pass

    def signal_default_value_single(self, tree):
        pass

    def signal_default_value_array(self, tree):
        pass

    def diagnostic_signals(self, tree):
        pass

    def diagnostic_signal_definition(self, tree):
        pass

    def frames(self, tree):
        pass

    def frame_definition(self, tree):
        pass

    def frame_signals(self, tree):
        pass

    def frame_signal(self, tree):
        pass

    def sporadic_frames(self, tree):
        pass

    def sporadic_frame_definition(self, tree):
        pass

    def event_triggered_frames(self, tree):
        pass

    def event_triggered_frame_definition(self, tree):
        pass

    def event_triggered_frame_definition_frames(self, tree):
        pass

    def diagnostic_frames(self, tree):
        pass

    def diagnostic_frame_definition(self, tree):
        pass

    def diagnostic_frame_signals(self, tree):
        pass

    def diagnostic_addresses(self, tree):
        pass

    def diagnostic_address(self, tree):
        pass

    def node_attributes(self, tree):
        pass

    def node_definition(self, tree):
        pass

    def node_definition_protocol(self, tree):
        pass

    def node_definition_configured_nad(self, tree):
        pass

    def node_definition_initial_nad(self, tree):
        pass

    def node_definition_product_id(self, tree):
        pass

    def node_definition_response_error(self, tree):
        pass

    def node_definition_fault_state_signals(self, tree):
        pass

    def node_definition_p2_min(self, tree):
        pass

    def node_definition_st_min(self, tree):
        pass

    def node_definition_n_as_timeout(self, tree):
        pass

    def node_definition_n_cr_timeout(self, tree):
        pass

    def node_definition_configurable_frames(self, tree):
        pass

    def node_definition_configurable_frames_20(self, tree):
        pass

    def node_definition_configurable_frames_21(self, tree):
        pass

    def node_definition_response_tolerance(self, tree):
        pass

    def node_definition_wakeup_time(self, tree):
        pass

    def node_definition_poweron_time(self, tree):
        pass

    def schedule_tables(self, tree):
        pass

    def schedule_table_definition(self, tree):
        pass

    def schedule_table_entry(self, tree):
        pass

    def schedule_table_command(self, tree):
        pass

    def schedule_table_command_masterreq(self, tree):
        pass

    def schedule_table_command_slaveresp(self, tree):
        pass

    def schedule_table_command_assignnad(self, tree):
        pass

    def schedule_table_command_conditionalchangenad(self, tree):
        pass

    def schedule_table_command_datadump(self, tree):
        pass

    def schedule_table_command_saveconfiguration(self, tree):
        pass

    def schedule_table_command_assignframeidrange(self, tree):
        pass

    def schedule_table_command_assignframeid(self, tree):
        pass

    def schedule_table_command_unassignframeid(self, tree):
        pass

    def schedule_table_command_freeformat(self, tree):
        pass

    def schedule_table_command_frame(self, tree):
        pass

    def signal_groups(self, tree):
        pass

    def signal_group(self, tree):
        pass

    def signal_encoding_types(self, tree):
        pass

    def signal_encoding_type(self, tree):
        pass

    def signal_encoding_logical_value(self, tree):
        pass

    def signal_encoding_physical_value(self, tree):
        pass

    def signal_encoding_bcd_value(self, tree):
        pass

    def signal_encoding_ascii_value(self, tree):
        pass

    def signal_encoding_text_value(self, tree):
        pass

    def signal_representations(self, tree):
        pass

    def signal_representation_node(self, tree):
        pass
